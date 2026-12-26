from agno.agent import Agent
from functools import cache
from pathlib import Path
from typing import Any
import tomli
import json
from jinja2 import Environment
import random

from ...utils import (
    log_info, log_warning,
    ENVIRONMENT_STATEMENT_FILE_NAME, CONTEXT_SCHEMA_FILE_NAME
)
from .. import LOGGER_NAME
from ..statistics import IasStatistics
from . import TEMPLATE_JSON_FILE_NAME, TEMPLATE_DIR_PREFIX, MAX_TRY_TIMES
from .responses import IntentAndSemantics
from .similarity_check import SemanticSimilarityChecker
from .llm_history import HistorySession
from .prompts import (
    PHASE1_USER_PROMPT_TEMPLATE,
    STRUCTURED_OUTPUT_ERROR_PROMPT,
    PHASE1_DUPLICATE_ERROR_PROMPT
)

@cache
def get_similarity_checker() -> SemanticSimilarityChecker:
    return SemanticSimilarityChecker()

def invent_intent_and_semantics(
    agno_agent: Agent, 
    current_index: int, 
    input_dir: Path, 
    output_dir: Path, 
    existing_dirs: list[Path] | None,
    few_shots: list[dict[str, Any]],
    similarity_check: bool,
    statistics: IasStatistics,
    history_session: HistorySession | None = None
) -> IntentAndSemantics | None:
    
    log_info(LOGGER_NAME, "Intent and semantics generation starts", center=True, symbol="~")
    
    # Get user prompt
    user_prompt, existing_template_semantics = _render_user_prompt(
        current_index,
        input_dir,
        output_dir,
        existing_dirs,
        few_shots
    )
    if history_session is not None:
        history_session.mark_initial_prompt(user_prompt)
    
    similarity_checker = get_similarity_checker() if similarity_check else None
    ias = None
    try_times = 0
    while try_times < MAX_TRY_TIMES:
        # Update and call agent
        agno_agent.response_model = IntentAndSemantics
        response = agno_agent.run(user_prompt, stream=False, history_session=history_session)
        ias = response.content
        
        # Check conversion result
        if not isinstance(ias, IntentAndSemantics):
            ias = None
            try_times += 1
            user_prompt = STRUCTURED_OUTPUT_ERROR_PROMPT
            continue
        
        # Check similarity
        if similarity_checker is None:
            break
        duplicate = similarity_checker.find_duplicate(ias.semantics, existing_template_semantics)
        if duplicate is None:
            break

        statistics.semantic_duplicate_count += 1
        ias = None
        try_times += 1
        user_prompt = _render_duplicate_semantics_prompt(duplicate)

    if ias is not None and history_session is not None:
        history_session.mark_accepted_output(ias)
    
    log_info(LOGGER_NAME, "Intent and semantics generation done", center=True, symbol="~", newlines=2)
    return ias

def _render_user_prompt(
    current_index: int,
    input_dir: Path, 
    output_dir: Path, 
    existing_dirs: list[Path] | None,
    few_shots: list[dict[str, Any]]
) -> tuple[str, list[str]]:
    # Read the environment statement
    environment_statement_path = input_dir / ENVIRONMENT_STATEMENT_FILE_NAME
    environment_statement = environment_statement_path.read_text(encoding="utf-8").strip()

    # Read the context schema
    context_schema_path = input_dir / CONTEXT_SCHEMA_FILE_NAME
    with open(context_schema_path, 'rb') as f:
        context_schema = tomli.load(f)['context_definitions']
    
    # Get existing template semantics
    existing_template_semantics = []
    if output_dir.exists():    
        for template_dir in output_dir.iterdir():
            if template_dir.is_dir() and \
                template_dir.name.startswith(TEMPLATE_DIR_PREFIX) and \
                int(template_dir.name.split('_')[-1]) < current_index:
                # Read JSON file and extract semantics field
                template_json_file_path = template_dir / TEMPLATE_JSON_FILE_NAME
                if template_json_file_path.exists():
                    with open(template_json_file_path, 'r', encoding='utf-8') as f:
                        template_data = json.load(f)
                        existing_template_semantics.append(template_data['semantics'])
                else:
                    log_warning(LOGGER_NAME, f"{TEMPLATE_JSON_FILE_NAME} file not found in {template_dir}")

    if existing_dirs:
        for existing_dir in existing_dirs:
            if existing_dir.is_dir():
                for template_dir in existing_dir.iterdir():
                    if template_dir.is_dir() and template_dir.name.startswith(TEMPLATE_DIR_PREFIX):
                        # Read JSON file and extract semantics field
                        template_json_file_path = template_dir / TEMPLATE_JSON_FILE_NAME
                        if template_json_file_path.exists():
                            with open(template_json_file_path, 'r', encoding='utf-8') as f:
                                template_data = json.load(f)
                                existing_template_semantics.append(template_data['semantics'])
                        else:
                            log_warning(LOGGER_NAME, f"{TEMPLATE_JSON_FILE_NAME} file not found in {template_dir}")

    # Build user prompt
    existing_template_semantics = random.sample(existing_template_semantics, k=len(existing_template_semantics))
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    user_prompt_template = jinjia_env.from_string(PHASE1_USER_PROMPT_TEMPLATE)
    user_prompt = user_prompt_template.render(
        environment_statement=environment_statement,
        context_schema=context_schema,
        existing_semantics=existing_template_semantics,
        examples=few_shots
    )
    
    return user_prompt, existing_template_semantics

def _render_duplicate_semantics_prompt(existing_semantics: str) -> str:
    jinjia_env = Environment(trim_blocks=True, lstrip_blocks=True)
    duplicate_semantics_prompt_template = jinjia_env.from_string(PHASE1_DUPLICATE_ERROR_PROMPT)
    duplicate_semantics_prompt = duplicate_semantics_prompt_template.render(
        existing_semantics=existing_semantics
    )
    return duplicate_semantics_prompt
