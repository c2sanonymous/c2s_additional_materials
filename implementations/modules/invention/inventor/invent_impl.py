import re
import tomli
from agno.agent import Agent
from pathlib import Path
from jinja2 import Environment
from typing import Any
from lark import Lark

from ...utils import log_info, log_warning, CONTEXT_SCHEMA_FILE_NAME
from .. import (
    LOGGER_NAME,
    BODY_GRAMMAR, 
    BG_LOGIC_PRODS, 
    BG_STR_CMP_PRODS, 
    BG_STR_CMP_TERMINALS, 
    BG_NUM_CMP_PRODS, 
    BG_NUM_CMP_TERMINALS
)
from ..statistics import ImplStatistics
from . import MAX_TRY_TIMES
from .responses import (
    StructureAndSignatures,
    BfuncImplementationNoCheck,
    BfuncImplementationWithCheck,
)
from .llm_history import HistorySession
from .prompts import (
    PHASE3_USER_PROMPT_TEMPLATE,
    PHASE3_NO_SEMANTIC_CHECK_RESPONSE_PROMPT,
    PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
    PHASE3_SEMANTIC_CHECK_FIELD_MUTUALLY_EXCLUSIVE_PROMPT,
    PHASE3_CONSISTENCY_ERROR_PROMPT_TEMPLATE,
    PHASE3_SYNTAX_ERROR_PROMPT_TEMPLATE,
    PHASE3_UNIT_ERROR_PROMPT_TEMPLATE,
    STRUCTURED_OUTPUT_ERROR_PROMPT
)
from .validators.semantic_validator import validate_predicate_semantics
from .validators.syntactic_validator import parse_predicates
from .validators.unit_analyzer import UnitAnalyzer

def invent_impl_without_semantic_validation(
    agno_agent: Agent, 
    input_dir: Path, 
    few_shots: list[dict[str, Any]],
    statistics: ImplStatistics,
    history_session: HistorySession | None = None
) -> BfuncImplementationNoCheck | None:
    
    log_info(LOGGER_NAME, "Implementations invention (no semantic check) starts", center=True, symbol="~")
    
    # Get field names
    str_field_names, num_field_names = _get_field_names(input_dir)
    str_field_name_regex = '|'.join(re.escape(name) for name in sorted(str_field_names, key=len, reverse=True))
    num_field_name_regex = '|'.join(re.escape(name) for name in sorted(num_field_names, key=len, reverse=True))
    
    # Initialize BfuncBodyParser
    grammar = BODY_GRAMMAR.format(
        str_field_name_regex=str_field_name_regex,
        num_field_name_regex=num_field_name_regex
    )
    parser = Lark(grammar, parser='earley', propagate_positions=True, ambiguity='resolve')

    # Get user prompt
    user_prompt = _render_user_prompt(str_field_name_regex, num_field_name_regex, False, few_shots)
    if history_session is not None:
        history_session.mark_initial_prompt(user_prompt)

    # Iterative generation
    bfunc_implementations = None
    try_times = 0
    while try_times < MAX_TRY_TIMES:
        # Update and call agent
        agno_agent.response_model = BfuncImplementationNoCheck
        response = agno_agent.run(user_prompt, stream=False, history_session=history_session)
        bfunc_implementations = response.content
    
        # Check conversion result
        if not isinstance(bfunc_implementations, BfuncImplementationNoCheck):
            bfunc_implementations = None
            try_times += 1
            user_prompt = STRUCTURED_OUTPUT_ERROR_PROMPT
            continue
        
        if not bfunc_implementations.bodies:
            log_warning(LOGGER_NAME, "Implementations invention (no feedback) returns empty result.")
            return None

        # Check syntax of each body
        predicates = parse_predicates(parser, bfunc_implementations.bodies)
        if not isinstance(predicates, str):
            break

        statistics.syntax_error_count += 1
        bfunc_implementations = None
        try_times += 1
        user_prompt = _render_syntax_error_prompt(predicates, False)

    if bfunc_implementations is not None and history_session is not None:
        history_session.mark_accepted_output(bfunc_implementations)

    log_info(LOGGER_NAME, "Implementations invention (no semantic check) done", center=True, symbol="~", newlines=2)
    return bfunc_implementations

def  invent_impl_with_semantic_validation(
    agno_agent: Agent, 
    input_dir: Path, 
    few_shots: list[dict[str, Any]],
    rollback_times: int,
    structure_and_signatures: StructureAndSignatures,
    statistics: ImplStatistics,
    history_session: HistorySession | None = None
) -> BfuncImplementationWithCheck | str | None:
    log_info(LOGGER_NAME, f"Implementations invention (with semantic check) (rollback {rollback_times} times) starts", center=True, symbol="~")
    
    # Get field names
    str_field_names, num_field_names = _get_field_names(input_dir)
    str_field_name_regex = '|'.join(re.escape(name) for name in sorted(str_field_names, key=len, reverse=True))
    num_field_name_regex = '|'.join(re.escape(name) for name in sorted(num_field_names, key=len, reverse=True))

    # Initialize BfuncBodyParser
    grammar = BODY_GRAMMAR.format(
        str_field_name_regex=str_field_name_regex,
        num_field_name_regex=num_field_name_regex
    )
    parser = Lark(grammar, parser='earley', propagate_positions=True, ambiguity='resolve')

    # Initialize UnitAnalyzer
    analyzer = UnitAnalyzer(input_dir)
    
    # Get user prompt
    user_prompt = _render_user_prompt(str_field_name_regex, num_field_name_regex, True, few_shots)
    if history_session is not None:
        history_session.mark_initial_prompt(user_prompt)
    
    # Iterative generation
    bfunc_implementations = None
    try_times = 0
    while try_times < MAX_TRY_TIMES:
        # Update and call agent
        agno_agent.response_model = BfuncImplementationWithCheck
        response = agno_agent.run(user_prompt, stream=False, history_session=history_session)
        instance = response.content
        
        # Check conversion result
        if not isinstance(instance, BfuncImplementationWithCheck):
            try_times += 1
            user_prompt = STRUCTURED_OUTPUT_ERROR_PROMPT
            continue
        
        if (
            (instance.reason is None) == (instance.bodies is None)
            or (instance.reason is not None and not instance.reason.strip())
        ):
            try_times += 1
            user_prompt = PHASE3_SEMANTIC_CHECK_FIELD_MUTUALLY_EXCLUSIVE_PROMPT
            continue
        
        if instance.reason is not None:
            return instance.reason
        bfunc_implementations = instance
            
        # Check syntax of each body
        predicates = parse_predicates(parser, bfunc_implementations.bodies)
        if isinstance(predicates, str):
            statistics.syntax_error_count += 1
            bfunc_implementations = None
            try_times += 1
            user_prompt = _render_syntax_error_prompt(predicates, True)
            continue

        # Check semantics of each body
        success, errors, passed_check_num = validate_predicate_semantics(
            structure_and_signatures.signatures,
            bfunc_implementations.bodies,
            analyzer,
            agno_agent,
            predicates,
            candidate_output=bfunc_implementations,
            phase3_history=history_session,
        )
        if success:
            break
        else:
            # Record semantic error count
            if passed_check_num == 0:
                statistics.consistency_error_count += 1
            elif passed_check_num == 1:
                statistics.unit_error_count += 1
            
            bfunc_implementations = None
            try_times += 1
            user_prompt = _render_semantic_error_prompt(errors, passed_check_num)
            continue

    if bfunc_implementations is not None and history_session is not None:
        history_session.mark_accepted_output(bfunc_implementations)
        
    log_info(LOGGER_NAME, f"Implementations invention (with semantic check) (rollback {rollback_times} times) done", center=True, symbol="~", newlines=2)
    return bfunc_implementations

def _get_field_names(input_dir: Path) -> tuple[list[str], list[str]]:
    str_field_names = []
    num_field_names = []

    context_schema_path = input_dir / CONTEXT_SCHEMA_FILE_NAME
    if not context_schema_path.exists():
        raise FileNotFoundError(f"Context schema file {context_schema_path} does not exist")
    with open(context_schema_path, 'rb') as f:
        fields = tomli.load(f)['context_definitions']['fields']
        for field_name, field_info in fields.items():
            if field_info['type'] in ['int', 'float']:
                num_field_names.append(field_name)
            else:
                str_field_names.append(field_name)
                
    return str_field_names, num_field_names

def _render_user_prompt(str_field_name_regex: str, num_field_name_regex: str, semantic_validation: bool, few_shots: list[dict[str, Any]]) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    user_prompt_template = jinjia_env.from_string(PHASE3_USER_PROMPT_TEMPLATE)
    user_prompt = user_prompt_template.render(
        is_llm_direct=False,
        response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT if semantic_validation else PHASE3_NO_SEMANTIC_CHECK_RESPONSE_PROMPT,
        bg_logic_prods=BG_LOGIC_PRODS.strip(),
        bg_str_cmp_prods=BG_STR_CMP_PRODS.strip(),
        bg_str_cmp_terminals=BG_STR_CMP_TERMINALS.format(str_field_name_regex=str_field_name_regex).strip(),
        bg_num_cmp_prods=BG_NUM_CMP_PRODS.strip(),
        bg_num_cmp_terminals=BG_NUM_CMP_TERMINALS.format(num_field_name_regex=num_field_name_regex).strip(),
        examples=few_shots,
    )
    return user_prompt

def _render_syntax_error_prompt(error_message: str, semantic_validation: bool) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    fix_syntax_error_prompt_template = jinjia_env.from_string(PHASE3_SYNTAX_ERROR_PROMPT_TEMPLATE)
    fix_syntax_error_prompt = fix_syntax_error_prompt_template.render(
        error_message=error_message,
        response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT if semantic_validation else PHASE3_NO_SEMANTIC_CHECK_RESPONSE_PROMPT,
    )
    return fix_syntax_error_prompt

def _render_semantic_error_prompt(error_message: str, passed_check_num: int) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    if passed_check_num == 0:
        consistency_error_prompt_template = jinjia_env.from_string(PHASE3_CONSISTENCY_ERROR_PROMPT_TEMPLATE)
        consistency_error_prompt = consistency_error_prompt_template.render(
            error_message=error_message,
            response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
        )
        return consistency_error_prompt
    else:
        assert passed_check_num == 1, f"passed_check_num must be 1, but got {passed_check_num}"
        unit_error_prompt_template = jinjia_env.from_string(PHASE3_UNIT_ERROR_PROMPT_TEMPLATE)
        unit_error_prompt = unit_error_prompt_template.render(
            error_message=error_message,
            response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
        )
        return unit_error_prompt
