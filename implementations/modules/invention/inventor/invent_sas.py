from agno.agent import Agent
from lark import Lark
from jinja2 import Environment
from typing import Any

from ...utils import log_info, log_warning
from .. import STRUCTURE_GRAMMAR, LOGGER_NAME
from ..statistics import SasStatistics
from . import MAX_TRY_TIMES
from .responses import StructureAndSignatures
from .llm_history import HistorySession
from .prompts import (
    PHASE2_USER_PROMPT_TEMPLATE,
    PHASE2_INCOMPLETE_RESPONSE_PROMPT,
    PHASE2_ROLLBACK_PROMPT_TEMPLATE,
    PHASE2_SYNTAX_ERROR_PROMPT_TEMPLATE,
    PHASE2_SEMANTIC_ERROR_PROMPT_TEMPLATE,
    STRUCTURED_OUTPUT_ERROR_PROMPT
)
from .validators.semantic_validator import validate_signature_consistency, validate_variable_scope
from .validators.syntactic_validator import parse_structure

def invent_sas_without_semantic_validation(
    agno_agent: Agent, 
    few_shots: list[dict[str, Any]], 
    statistics: SasStatistics,
    history_session: HistorySession | None = None
) -> StructureAndSignatures | None:
    
    log_info(LOGGER_NAME, "Structure and signatures invention (no semantic check) starts", center=True, symbol="~")
    
    # Initialize StructureParser
    parser = Lark(STRUCTURE_GRAMMAR, parser='earley', propagate_positions=True, ambiguity='resolve')
    
    # Get user prompt
    user_prompt = _render_user_prompt(few_shots)
    if history_session is not None:
        history_session.mark_initial_prompt(user_prompt)
    
    # Iterative generation
    structure_and_signatures = None
    try_times = 0
    while try_times < MAX_TRY_TIMES:
        # Update and call agent
        agno_agent.response_model = StructureAndSignatures
        response = agno_agent.run(user_prompt, stream=False, history_session=history_session)
        structure_and_signatures = response.content
    
        # Check conversion result
        if not isinstance(structure_and_signatures, StructureAndSignatures):
            structure_and_signatures = None
            try_times += 1
            user_prompt = STRUCTURED_OUTPUT_ERROR_PROMPT
            continue
        
        if structure_and_signatures.is_incomplete():
            structure_and_signatures = None
            try_times += 1
            user_prompt = PHASE2_INCOMPLETE_RESPONSE_PROMPT
            continue

        if structure_and_signatures.structure is None or structure_and_signatures.signatures is None:
            log_warning(LOGGER_NAME, "Structure and signatures invention returns empty result.")
            return None
        
        # Check structure
        tree = parse_structure(parser, structure_and_signatures.structure)
        if not isinstance(tree, str):
            break

        statistics.syntax_error_count += 1
        structure_and_signatures = None
        try_times += 1
        user_prompt = _render_syntax_error_prompt(tree)

    if structure_and_signatures is not None and history_session is not None:
        history_session.mark_accepted_output(structure_and_signatures)
    
    log_info(LOGGER_NAME, "Structure and signatures invention (no semantic check) done", center=True, symbol="~", newlines=2)
    return structure_and_signatures

def invent_sas_with_semantic_validation(
    agno_agent: Agent, 
    few_shots: list[dict[str, Any]], 
    rollback_times: int, 
    rollback_reason: str,
    statistics: SasStatistics,
    history_session: HistorySession | None = None
) -> StructureAndSignatures | None:
    
    log_info(LOGGER_NAME, f"Structure and signatures invention (with semantic check) (rollback {rollback_times} times) starts", center=True, symbol="~")
    
    # Get user prompt
    if rollback_times > 0:
        user_prompt = _render_rollback_prompt(rollback_reason)
    else:
        user_prompt = _render_user_prompt(few_shots)
    if history_session is not None:
        history_session.mark_initial_prompt(user_prompt)
        
    # Initialize StructureParser
    parser = Lark(STRUCTURE_GRAMMAR, parser='earley', propagate_positions=True, ambiguity='resolve')
    
    # Iterative generation
    structure_and_signatures = None
    try_times = 0
    while try_times < MAX_TRY_TIMES:  
        # Update and call agent
        agno_agent.response_model = StructureAndSignatures      
        response = agno_agent.run(user_prompt, stream=False, history_session=history_session)
        structure_and_signatures = response.content
        
        # Check conversion result
        if not isinstance(structure_and_signatures, StructureAndSignatures):
            structure_and_signatures = None
            try_times += 1
            user_prompt = STRUCTURED_OUTPUT_ERROR_PROMPT
            continue
        
        if structure_and_signatures.is_incomplete():
            structure_and_signatures = None
            try_times += 1
            user_prompt = PHASE2_INCOMPLETE_RESPONSE_PROMPT
            continue

        if structure_and_signatures.structure is None or structure_and_signatures.signatures is None:
            log_warning(LOGGER_NAME, "Structure and signatures invention returns empty result.")
            return None

        # Check structure
        tree = parse_structure(parser, structure_and_signatures.structure)
        if isinstance(tree, str):
            statistics.syntax_error_count += 1
            structure_and_signatures = None
            try_times += 1
            user_prompt = _render_syntax_error_prompt(tree)
            continue

        # Check variable scope and predicate signatures
        error = validate_variable_scope(tree)
        if error is None:
            error = validate_signature_consistency(tree, structure_and_signatures.signatures)
        if error is None:
            break

        statistics.semantic_error_count += 1
        structure_and_signatures = None
        try_times += 1
        user_prompt = _render_semantics_error_prompt(error)
    
    if structure_and_signatures is not None and history_session is not None:
        history_session.mark_accepted_output(structure_and_signatures)

    log_info(LOGGER_NAME, f"Structure and signatures invention (with semantic check) (rollback {rollback_times} times) done", center=True, symbol="~", newlines=2)
    return structure_and_signatures

def _render_user_prompt(few_shots: list[dict[str, Any]]) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    user_prompt_template = jinjia_env.from_string(PHASE2_USER_PROMPT_TEMPLATE)
    user_prompt = user_prompt_template.render(
        structure_grammar=STRUCTURE_GRAMMAR,
        examples=few_shots
    )
    return user_prompt

def _render_rollback_prompt(rollback_reason: str) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    rollback_prompt_template = jinjia_env.from_string(PHASE2_ROLLBACK_PROMPT_TEMPLATE)
    rollback_prompt = rollback_prompt_template.render(
        rollback_reason=rollback_reason
    )
    return rollback_prompt

def _render_syntax_error_prompt(error_msg: str) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    fix_error_prompt_template = jinjia_env.from_string(PHASE2_SYNTAX_ERROR_PROMPT_TEMPLATE)
    fix_error_prompt = fix_error_prompt_template.render(
        error_message=error_msg
    )
    return fix_error_prompt        

def _render_semantics_error_prompt(error_msg: str) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    fix_error_prompt_template = jinjia_env.from_string(PHASE2_SEMANTIC_ERROR_PROMPT_TEMPLATE)
    fix_error_prompt = fix_error_prompt_template.render(
        error_message=error_msg
    )
    return fix_error_prompt
