import shutil
import json
import time
from typing import Any
from pathlib import Path

from ...utils import (
    log_info, log_warning, log_error,
    FEW_SHOTS_DIR_NAME
)
from .. import LOGGER_NAME
from ..statistics import (
    TemplateStatistics, IasStatistics, 
    SasStatistics, ImplStatistics,
    RewriteStatistics, ReimagineStatistics
)
from . import (
    INTENT_AND_SEMANTICS_FILE_NAME,
    STRUCTURE_AND_SIGNATURES_FILE_NAME,
    BFUNC_IMPLEMENTATION_FILE_NAME,
    RESTRICTIONS_INVT_FILE_NAME,
    TEMPLATE_JSON_FILE_NAME,
    TEMPLATE_DIR_PREFIX,
    STATISTICS_FILE_NAME,
    MAX_REIMAGINE_ROLLBACK,
    MAX_REWRITE_ROLLBACK
)
from .responses import (
    IntentAndSemantics, 
    StructureAndSignatures, 
    Bfunc,
    SymbolRestrictions,
    Template,
    BfuncImplementationNoCheck,
    BfuncImplementationWithCheck
)
from .invent_ias import invent_intent_and_semantics
from .invent_sas import invent_sas_without_semantic_validation, invent_sas_with_semantic_validation
from .invent_impl import invent_impl_without_semantic_validation, invent_impl_with_semantic_validation
from .invent_rst import invent_restrictions
from .llm_agent import collect_agent_usage, init_agent
from .llm_history import HistorySession


def invent(
    invention_index: int, 
    input_dir: Path, 
    output_dir: Path, 
    existing_dirs: list[Path] | None,
    similarity_check: bool,
    semantic_validation: bool,
    parameter_domain_discretization: bool
) -> None:
    """
    Main invention function with rollback support.
    
    Architecture:
        - Layer 1 (outer): Reimagine Rollback - triggered by similarity_check (structure+impl duplicate → retry from semantics)
        - Layer 2 (middle): Rewrite Rollback - triggered by semantic_validation (cannot implement → retry structure)
        - Layer 3 (inner): Up to 5 generation attempts per phase, excluding network retries
    """
    
    log_info(LOGGER_NAME, f"The {invention_index + 1} times invention starts", center=True, symbol="+")
    
    # Create template directory
    template_dir = output_dir / f'{TEMPLATE_DIR_PREFIX}{invention_index + 1}'
    if template_dir.exists():
        log_warning(LOGGER_NAME, f"Directory {TEMPLATE_DIR_PREFIX}{invention_index + 1} already exists, remove it")
        shutil.rmtree(template_dir)
    template_dir.mkdir(parents=True, exist_ok=False)
    
    #Create statistics for timing
    final_stats = TemplateStatistics()

    # Each template has one agent and one deadline across all phases and rollbacks.
    few_shots = _get_few_shots(input_dir)
    agno_agent = init_agent()
    if agno_agent is None:
        log_warning(LOGGER_NAME, f"The {invention_index + 1} times invention failed")
        final_stats.save_to_file(template_dir / STATISTICS_FILE_NAME)
        log_info(LOGGER_NAME, f"Statistics saved to {template_dir / STATISTICS_FILE_NAME}")
        log_info(LOGGER_NAME, f"The {invention_index + 1} times invention done", center=True, symbol="+", newlines=4)
        return

    try:
        with final_stats.time_template():
            if similarity_check:
                # Has Reimagine Rollback: check structure+implementation duplicate
                success = _invent_with_reimagine_rollback(
                    agno_agent, 
                    invention_index, 
                    input_dir, 
                    output_dir,
                    template_dir, 
                    existing_dirs,
                    few_shots, 
                    semantic_validation,
                    parameter_domain_discretization,
                    final_stats
                )
            else:
                # No Reimagine Rollback: directly invent one template
                success = _invent_without_reimagine_rollback(
                    agno_agent, 
                    invention_index, 
                    input_dir, 
                    output_dir,
                    template_dir, 
                    existing_dirs,
                    few_shots, 
                    semantic_validation,
                    parameter_domain_discretization,
                    final_stats
                )
        
        if success:
            log_info(LOGGER_NAME, f"The {invention_index + 1} times invention succeeded")
        else:
            log_warning(LOGGER_NAME, f"The {invention_index + 1} times invention failed")
        
    finally:
        # Ensure statistics are saved even if there's an exception
        _attach_agent_usage(final_stats, agno_agent)
        final_stats.save_to_file(template_dir / STATISTICS_FILE_NAME)
        log_info(LOGGER_NAME, f"Statistics saved to {template_dir / STATISTICS_FILE_NAME}")
    
    log_info(LOGGER_NAME, f"The {invention_index + 1} times invention done", center=True, symbol="+", newlines=4)

def _attach_agent_usage(final_stats: TemplateStatistics, agno_agent: Any | None) -> None:
    if agno_agent is None:
        return
    token_usage, requests, model = collect_agent_usage(agno_agent)
    final_stats.token_usage = token_usage
    final_stats.llm_requests = requests
    if model is not None:
        final_stats.model = model

def _get_few_shots(input_dir: Path) -> list[dict[str, Any]]:
    
    few_shots_dir = input_dir / FEW_SHOTS_DIR_NAME
    if not few_shots_dir.exists():
        log_warning(LOGGER_NAME, f"Few shots directory {few_shots_dir} does not exist, using zero-shot")
        return []
    
    few_shots = []
    for shot_dir in sorted(few_shots_dir.iterdir()):
        if shot_dir.is_dir() and shot_dir.name.startswith('shot'):
            intent_and_semantics_file = shot_dir / INTENT_AND_SEMANTICS_FILE_NAME
            structure_and_signatures_file = shot_dir / STRUCTURE_AND_SIGNATURES_FILE_NAME
            bfunc_implementation_file = shot_dir / BFUNC_IMPLEMENTATION_FILE_NAME
            restrictions_file = shot_dir / RESTRICTIONS_INVT_FILE_NAME
            
            if any(not file.exists() for file in [intent_and_semantics_file, structure_and_signatures_file, bfunc_implementation_file, restrictions_file]):
                log_warning(LOGGER_NAME, f"Few shot {shot_dir} is incomplete, ignored")
                continue
            
            intent_and_semantics = json.loads(intent_and_semantics_file.read_text(encoding="utf-8"))
            structure_and_signatures = json.loads(structure_and_signatures_file.read_text(encoding="utf-8"))
            bfunc_implementations = json.loads(bfunc_implementation_file.read_text(encoding="utf-8"))
            restrictions = json.loads(restrictions_file.read_text(encoding="utf-8"))
            
            few_shots.append({
                "intent_and_semantics": intent_and_semantics,
                "structure_and_signatures": structure_and_signatures,
                "bfunc_implementations": bfunc_implementations,
                "restrictions": restrictions
            })
            
    return few_shots

def _check_structure_implementation_duplicate(
    structure: str,
    bfunc_implementations: list,
    output_dir: Path,
    current_template_index: int,
    existing_dirs: list[Path] | None
) -> tuple[bool, str | None]:
    """
    Check if structure + implementation is identical to any existing template.
    
    Returns:
        (is_duplicate, duplicate_template_name)
    """
    
    def _is_bfuncs_implementation_identical(impls1: list, impls2: list) -> bool:
        """Check if two bfunc implementation lists are identical."""
        if len(impls1) != len(impls2):
            return False
        
        # Convert impls1 (BfuncBody objects) to dict format for comparison
        impls1_dict = [{'id': impl.id, 'implementation': impl.implementation} for impl in impls1]
        
        # Sort by id for comparison
        sorted_impls1 = sorted(impls1_dict, key=lambda x: x.get('id', ''))
        sorted_impls2 = sorted(impls2, key=lambda x: x.get('id', ''))
        
        for impl1, impl2 in zip(sorted_impls1, sorted_impls2):
            # Only compare implementation field (exact match, no strip)
            if impl1.get('implementation', '') != impl2.get('implementation', ''):
                return False
        
        return True
    
    # Collect all existing templates
    existing_templates = []
    
    # 1. Load from output_dir (exclude current and later templates)
    if output_dir.exists():
        for template_dir in output_dir.iterdir():
            if not template_dir.is_dir() or not template_dir.name.startswith(TEMPLATE_DIR_PREFIX):
                continue
            
            # Extract template number
            try:
                template_num = int(template_dir.name.split('_')[1])
                if template_num >= current_template_index:
                    continue  # Skip current and later templates
            except (IndexError, ValueError):
                continue
            
            template_file = template_dir / TEMPLATE_JSON_FILE_NAME
            if template_file.exists():
                try:
                    with open(template_file, 'r', encoding='utf-8') as f:
                        data = json.load(f)
                        existing_templates.append({
                            'name': template_dir.name,
                            'structure': data.get('structure', ''),
                            'bfuncs': data.get('bfuncs', [])
                        })
                except Exception as e:
                    log_warning(LOGGER_NAME, f"Failed to read {template_file}: {e}")
                    continue
    
    # 2. Load from existing_dirs
    if existing_dirs:
        for existing_dir in existing_dirs:
            if not existing_dir.exists() or not existing_dir.is_dir():
                continue
            
            for template_dir in existing_dir.iterdir():
                if not template_dir.is_dir() or not template_dir.name.startswith(TEMPLATE_DIR_PREFIX):
                    continue
                
                template_file = template_dir / TEMPLATE_JSON_FILE_NAME
                if template_file.exists():
                    try:
                        with open(template_file, 'r', encoding='utf-8') as f:
                            data = json.load(f)
                            existing_templates.append({
                                'name': f"{existing_dir.name}/{template_dir.name}",
                                'structure': data.get('structure', ''),
                                'bfuncs': data.get('bfuncs', [])
                            })
                    except Exception as e:
                        log_warning(LOGGER_NAME, f"Failed to read {template_file}: {e}")
                        continue
    
    # 3. Check for duplicates
    structure_normalized = structure.strip()
    
    # Empty structure should not be considered as duplicate
    if not structure_normalized:
        return False, None
    
    for existing in existing_templates:
        # Check if structure is identical (skip if existing structure is empty)
        existing_structure = existing['structure'].strip()
        if not existing_structure or existing_structure != structure_normalized:
            continue
        
        # Check if bfuncs implementation is identical
        if _is_bfuncs_implementation_identical(bfunc_implementations, existing['bfuncs']):
            return True, existing['name']
    
    return False, None


# ========== Core Invention Functions ==========

def _invent_with_reimagine_rollback(
    agno_agent: Any, 
    invention_index: int, 
    input_dir: Path, 
    output_dir: Path,
    template_dir: Path, 
    existing_dirs: list[Path] | None,
    few_shots: list[dict[str, Any]],
    semantic_validation: bool,
    parameter_domain_discretization: bool,
    final_stats: TemplateStatistics
) -> bool:
    """
    Invention with Reimagine Rollback: check structure+implementation duplicate and retry from semantics.
    
    Only duplicate triggers reimagine rollback. Other failures return immediately.
    
    Args:
        final_stats: TemplateStatistics object to be filled with statistics
    
    Returns:
        success: whether the template was successfully generated
    """
    reimagine_rollback_times = 0
    
    while reimagine_rollback_times < MAX_REIMAGINE_ROLLBACK:
        log_info(
            LOGGER_NAME,
            f"Reimagine rollback attempt {reimagine_rollback_times + 1}/{MAX_REIMAGINE_ROLLBACK}",
            center=True,
            symbol="="
        )
        
        # Create statistics for this reimagine attempt
        attempt = ReimagineStatistics(
            attempt_number=reimagine_rollback_times + 1,
            result="pending"
        )
        
        with attempt.time_reimagine():
            # Generate one complete template
            success, intent_and_semantics, structure_and_signatures, bfunc_implementations, restrictions, bfunc_symbol_dict = _invent_once(
                agno_agent,
                invention_index,
                input_dir,
                output_dir,
                existing_dirs,
                few_shots,
                similarity_check=True,  # Check semantic duplicate
                semantic_validation=semantic_validation,
                parameter_domain_discretization=parameter_domain_discretization,
                ias_stats=attempt.ias,
                rewrites=attempt.rewrites
            )
            
            if success:
                # Check for structure + implementation duplicate
                is_duplicate, duplicate_name = _check_structure_implementation_duplicate(
                    structure_and_signatures.structure,
                    bfunc_implementations.bodies,
                    output_dir,
                    invention_index + 1,
                    existing_dirs
                )

            if not success or time.monotonic() >= agno_agent.deadline:
                # Template generation failed - record this attempt
                attempt.result = "failed"
                final_stats.reimagine_attempts.append(attempt)
                
                log_warning(LOGGER_NAME, f"Template generation failed")
                final_stats.reimagine_rollback_count = reimagine_rollback_times
                return False
            
            if is_duplicate:
                # Record this duplicate attempt (don't save files)
                attempt.result = "duplicate"
                attempt.duplicate_with = duplicate_name
                final_stats.reimagine_attempts.append(attempt)
                
                log_warning(
                    LOGGER_NAME,
                    f"Detected structure + implementation duplicate with {duplicate_name}, "
                    f"triggering reimagine rollback ({reimagine_rollback_times + 1}/{MAX_REIMAGINE_ROLLBACK})"
                )
                reimagine_rollback_times += 1
                continue
            
            # Success! No duplicate, now save all files
            _dump_intent_and_semantics(intent_and_semantics, template_dir)
            _dump_structure_and_signatures(structure_and_signatures, template_dir)
            _dump_bfunc_implementations(bfunc_implementations, template_dir)
            if restrictions is not None:
                _dump_restrictions(restrictions, template_dir)
            
            # Build and save final template
            template = _build_template(
                intent_and_semantics,
                structure_and_signatures,
                bfunc_implementations,
                restrictions,
                bfunc_symbol_dict
            )
            _dump_template(template, template_dir)
            
            # Record this successful attempt
            attempt.result = "success"
            attempt.duplicate_with = None
            final_stats.reimagine_attempts.append(attempt)
            
            # Mark final stats as successful
            final_stats.success = True
            final_stats.reimagine_rollback_count = reimagine_rollback_times
            
            log_info(
                LOGGER_NAME,
                f"Template generated successfully after {reimagine_rollback_times} reimagine rollback(s)"
            )
            return True
    
    # Reached max reimagine rollback limit
    log_warning(
        LOGGER_NAME,
        f"Failed after {MAX_REIMAGINE_ROLLBACK} reimagine rollback attempts"
    )
    final_stats.reimagine_rollback_count = reimagine_rollback_times
    return False


def _invent_without_reimagine_rollback(
    agno_agent: Any,
    invention_index: int,
    input_dir: Path,
    output_dir: Path,
    template_dir: Path,
    existing_dirs: list[Path] | None,
    few_shots: list[dict[str, Any]],
    semantic_validation: bool,
    parameter_domain_discretization: bool,
    final_stats: TemplateStatistics
) -> bool:
    """
    Invention without Reimagine Rollback: no structure+implementation duplicate check.
    
    Args:
        final_stats: TemplateStatistics object to be filled with statistics
    
    Returns:
        success: whether the template was successfully generated
    """
    # Create statistics for this single reimagine attempt
    attempt = ReimagineStatistics(
        attempt_number=1,
        result="pending"
    )
    
    with attempt.time_reimagine():
        # Generate one complete template
        success, intent_and_semantics, structure_and_signatures, bfunc_implementations, restrictions, bfunc_symbol_dict = _invent_once(
            agno_agent,
            invention_index,
            input_dir,
            output_dir,
            existing_dirs,
            few_shots,
            similarity_check=False,  # No structure+impl duplicate check
            semantic_validation=semantic_validation,
            parameter_domain_discretization=parameter_domain_discretization,
            ias_stats=attempt.ias,
            rewrites=attempt.rewrites
        )
    
    # Validation can finish after the last LLM response has arrived.
    if success and time.monotonic() >= agno_agent.deadline:
        success = False

    # Record this single attempt and save files if successful
    if success:
        # Save all files
        _dump_intent_and_semantics(intent_and_semantics, template_dir)
        _dump_structure_and_signatures(structure_and_signatures, template_dir)
        _dump_bfunc_implementations(bfunc_implementations, template_dir)
        if restrictions is not None:
            _dump_restrictions(restrictions, template_dir)
        
        # Build and save final template
        template = _build_template(
            intent_and_semantics,
            structure_and_signatures,
            bfunc_implementations,
            restrictions,
            bfunc_symbol_dict
        )
        _dump_template(template, template_dir)
        
        attempt.result = "success"
        final_stats.success = True
    else:
        # Record failed attempt
        attempt.result = "failed"
    
    # Always record the attempt (success or failure)
    final_stats.reimagine_attempts.append(attempt)
    
    return success


def _invent_once(
    agno_agent: Any, 
    invention_index: int, 
    input_dir: Path, 
    output_dir: Path,
    existing_dirs: list[Path] | None,
    few_shots: list[dict[str, Any]],
    similarity_check: bool,
    semantic_validation: bool,
    parameter_domain_discretization: bool,
    ias_stats: IasStatistics,
    rewrites: list[RewriteStatistics]
) -> tuple[bool, IntentAndSemantics | None, StructureAndSignatures | None, BfuncImplementationWithCheck | None, SymbolRestrictions | None, dict | None]:
    """
    Generate one complete template (intent and semantics + structure + implementation + restrictions).
    
    NOTE: This function does NOT save files to avoid overwriting during reimagine rollback.
    The caller should save files only after confirming no duplicate.
    
    Returns:
        (success, intent_and_semantics, structure_and_signatures, bfunc_implementations, restrictions, bfunc_symbol_dict)
    """
    
    try:
        # Phase 1: Generate intent and semantics
        phase1_history = HistorySession(name="phase1")
        with ias_stats.time_ias(agno_agent.tracker.requests):
            intent_and_semantics = invent_intent_and_semantics(
                agno_agent,
                invention_index + 1,
                input_dir,
                output_dir,
                existing_dirs,
                few_shots,
                similarity_check=similarity_check,
                statistics=ias_stats,
                history_session=phase1_history
            )
        
        if intent_and_semantics is None:
            log_warning(LOGGER_NAME, f"Intent and semantics generation failed")
            return False, None, None, None, None, None

        phase1_accepted_messages = phase1_history.accepted_exchange()
        
        # Phase 2-3: Generate structure and implementation
        if semantic_validation:
            # With semantic validation and Rewrite Rollback
            success, structure_and_signatures, bfunc_implementations, restriction_seed_messages = _invent_structure_and_implementation_with_rewrite_rollback(
                agno_agent,
                input_dir,
                few_shots,
                phase1_accepted_messages,
                rewrites
            )
            
            if not success:
                return False, None, None, None, None, None
        else:
            # Without semantic validation and Rewrite Rollback
            success, structure_and_signatures, bfunc_implementations, restriction_seed_messages = _invent_structure_and_implementation_without_rewrite_rollback(
                agno_agent,
                input_dir,
                few_shots,
                phase1_accepted_messages,
                rewrites
            )
            
            if not success:
                return False, None, None, None, None, None
        
        # Phase 4: Generate restrictions (optional)
        if parameter_domain_discretization:
            restriction_history = HistorySession.from_seed(
                name="restrictions",
                messages=restriction_seed_messages,
            )
            restrictions, bfunc_symbol_dict = invent_restrictions(
                agno_agent,
                input_dir,
                structure_and_signatures,
                bfunc_implementations,
                few_shots,
                history_session=restriction_history,
            )
        else:
            restrictions, bfunc_symbol_dict = None, None
        
        # Return intent_and_semantics, structure, implementation, restrictions, and symbol dict
        # NOTE: Files are NOT saved here to avoid overwriting on reimagine rollback
        # The caller should save files only after confirming no duplicate
        return True, intent_and_semantics, structure_and_signatures, bfunc_implementations, restrictions, bfunc_symbol_dict
        
    except Exception as e:
        log_error(LOGGER_NAME, f"Exception during invention: {e}")
        return False, None, None, None, None, None


def _invent_structure_and_implementation_with_rewrite_rollback(
    agno_agent: Any,
    input_dir: Path,
    few_shots: list[dict[str, Any]],
    phase1_accepted_messages: list[dict[str, str]],
    rewrites: list[RewriteStatistics]
) -> tuple[bool, StructureAndSignatures | None, BfuncImplementationWithCheck | None, list[dict[str, str]]]:
    """
    Generate structure + implementation with Rewrite Rollback loop (for semantic_validation=True).
    
    Records all rewrite attempts in the rewrites list.
    
    Returns:
        (success, structure_and_signatures, bfunc_implementations, accepted_messages_for_next_phase)
    """
    
    rewrite_rollback_times = 0
    rewrite_rollback_reason = None
    phase2_history = HistorySession.from_seed(
        name="phase2",
        messages=phase1_accepted_messages
    )
    
    while rewrite_rollback_times < MAX_REWRITE_ROLLBACK:
        # Create statistics for this rewrite attempt
        rewrite = RewriteStatistics(
            attempt_number=rewrite_rollback_times + 1,
            result="failed"
        )
        rewrites.append(rewrite)
        
        with rewrite.time_rewrite():
            # Phase 2: Generate structure and signatures
            with rewrite.sas_stats.time_phase(agno_agent.tracker.requests):
                structure_and_signatures = invent_sas_with_semantic_validation(
                    agno_agent,
                    few_shots,
                    rewrite_rollback_times,
                    rewrite_rollback_reason,
                    statistics=rewrite.sas_stats,
                    history_session=phase2_history
                )
            
            if structure_and_signatures is None:
                log_warning(LOGGER_NAME, f"Structure and signatures generation failed")
                return False, None, None, []

            phase3_history = HistorySession.from_seed(
                name="phase3",
                messages=[
                    *phase1_accepted_messages,
                    *phase2_history.accepted_exchange(),
                ],
            )
            
            # Phase 3: Generate implementation
            with rewrite.impl_stats.time_phase(agno_agent.tracker.requests):
                response = invent_impl_with_semantic_validation(
                    agno_agent,
                    input_dir,
                    few_shots,
                    rewrite_rollback_times,
                    structure_and_signatures,
                    statistics=rewrite.impl_stats,
                    history_session=phase3_history
                )
            
            if response is None:
                log_warning(LOGGER_NAME, f"Implementation generation failed")
                return False, None, None, []
            
            # Check if implementation stage requests rewrite rollback
            if isinstance(response, str):
                rewrite_rollback_reason = response
                rewrite.result = "cannot_implement"
                
                log_info(
                    LOGGER_NAME,
                    f"Implementation stage triggered rewrite rollback: {rewrite_rollback_reason}"
                )
                rewrite_rollback_times += 1
                continue
            
            # Success
            bfunc_implementations = response
            rewrite.result = "success"
            
            return True, structure_and_signatures, bfunc_implementations, [
                *phase1_accepted_messages,
                *phase2_history.accepted_exchange(),
                *phase3_history.accepted_exchange(),
            ]
    
    # Reached max rewrite rollback limit
    return False, None, None, []


def _invent_structure_and_implementation_without_rewrite_rollback(
    agno_agent: Any,
    input_dir: Path,
    few_shots: list[dict[str, Any]],
    phase1_accepted_messages: list[dict[str, str]],
    rewrites: list[RewriteStatistics]
) -> tuple[bool, StructureAndSignatures | None, BfuncImplementationWithCheck | None, list[dict[str, str]]]:
    """
    Generate structure + implementation without Rewrite Rollback loop (for semantic_validation=False).
    
    Records one rewrite attempt in the rewrites list.
    
    Returns:
        (success, structure_and_signatures, bfunc_implementations, accepted_messages_for_next_phase)
    """
    # Create statistics for this single attempt
    rewrite = RewriteStatistics(
        attempt_number=1,
        result="failed"
    )
    rewrites.append(rewrite)
    
    with rewrite.time_rewrite():
        phase2_history = HistorySession.from_seed(
            name="phase2",
            messages=phase1_accepted_messages
        )

        # Phase 2: Generate structure and signatures
        with rewrite.sas_stats.time_phase(agno_agent.tracker.requests):
            structure_and_signatures = invent_sas_without_semantic_validation(
                agno_agent,
                few_shots,
                statistics=rewrite.sas_stats,
                history_session=phase2_history
            )
        
        if structure_and_signatures is None:
            log_warning(LOGGER_NAME, f"Structure and signatures invention failed")
            return False, None, None, []

        phase3_history = HistorySession.from_seed(
            name="phase3",
            messages=[
                *phase1_accepted_messages,
                *phase2_history.accepted_exchange(),
            ],
        )
        
        # Phase 3: Generate implementation
        with rewrite.impl_stats.time_phase(agno_agent.tracker.requests):
            bfunc_implementations = invent_impl_without_semantic_validation(
                agno_agent,
                input_dir,
                few_shots,
                statistics=rewrite.impl_stats,
                history_session=phase3_history
            )
        
        if bfunc_implementations is None:
            log_warning(LOGGER_NAME, f"Bfunc implementations invention failed")
            return False, None, None, []
        
        # Success
        rewrite.result = "success"
        
        return True, structure_and_signatures, bfunc_implementations, [
            *phase1_accepted_messages,
            *phase2_history.accepted_exchange(),
            *phase3_history.accepted_exchange(),
        ]



# ========== Dump Functions ==========

def _dump_intent_and_semantics(intent_and_semantics: IntentAndSemantics, template_dir: Path) -> None:
    intent_and_semantics_file = template_dir / INTENT_AND_SEMANTICS_FILE_NAME
    
    with open(intent_and_semantics_file, "w", encoding="utf-8") as f:
        json.dump(intent_and_semantics.model_dump(), f, indent=2, ensure_ascii=False)
    
    log_info(LOGGER_NAME, f"Intent and semantics saved to {intent_and_semantics_file}")

def _dump_structure_and_signatures(structure_and_signatures: StructureAndSignatures, template_dir: Path) -> None:
    structure_and_signatures_file = template_dir / STRUCTURE_AND_SIGNATURES_FILE_NAME
    
    with open(structure_and_signatures_file, "w", encoding="utf-8") as f:
        json.dump(structure_and_signatures.model_dump(), f, indent=2, ensure_ascii=False)
    
    log_info(LOGGER_NAME, f"Structure and signatures saved to {structure_and_signatures_file}")

def _dump_bfunc_implementations(bfunc_implementations: BfuncImplementationNoCheck | BfuncImplementationWithCheck, template_dir: Path) -> None:
    bfunc_implementations_file = template_dir / BFUNC_IMPLEMENTATION_FILE_NAME
    
    with open(bfunc_implementations_file, "w", encoding="utf-8") as f:
        json.dump(bfunc_implementations.model_dump(), f, indent=2, ensure_ascii=False)
    
    log_info(LOGGER_NAME, f"Bfunc implementations saved to {bfunc_implementations_file}")

def _dump_restrictions(restrictions: SymbolRestrictions, template_dir: Path) -> None:
    restrictions_file = template_dir / RESTRICTIONS_INVT_FILE_NAME
    
    with open(restrictions_file, "w", encoding="utf-8") as f:
        json.dump(restrictions.model_dump(), f, indent=2, ensure_ascii=False)
    
    log_info(LOGGER_NAME, f"Restrictions saved to {restrictions_file}")

def _build_template(
    intent_and_semantics: IntentAndSemantics, 
    structure_and_signatures: StructureAndSignatures, 
    bfunc_implementations: BfuncImplementationNoCheck | BfuncImplementationWithCheck,
    restrictions: SymbolRestrictions | None,
    bfunc_symbol_dict: dict[str, set[str]] | None
) -> Template:
    # Check the number of signatures and implementations
    if len(structure_and_signatures.signatures) != len(bfunc_implementations.bodies):
        raise ValueError(
            f"The number of signatures ({len(structure_and_signatures.signatures)}) "
            f"does not match the number of implementations ({len(bfunc_implementations.bodies)})"
        )
    
    # Check if all signature IDs have corresponding implementations
    signature_ids = {sig.id for sig in structure_and_signatures.signatures}
    implementation_ids = {body.id for body in bfunc_implementations.bodies}
    
    missing_implementations = signature_ids - implementation_ids
    if missing_implementations:
        raise ValueError(f"Missing implementations for the following IDs: {', '.join(missing_implementations)}")
    
    extra_implementations = implementation_ids - signature_ids
    if extra_implementations:
        raise ValueError(f"Extra implementations for the following IDs: {', '.join(extra_implementations)}")
    
    # Create bfuncs list
    bfuncs = []
    
    # Iterate through all signatures
    for signature in structure_and_signatures.signatures:
        # Find corresponding implementation
        implementation = next(
            (body.implementation for body in bfunc_implementations.bodies if body.id == signature.id),
            None
        )
        
        if implementation is None:
            raise ValueError(f"No implementation found for bfunc ID {signature.id}")
        
        # Find corresponding restrictions
        if bfunc_symbol_dict is None or restrictions is None or signature.id not in bfunc_symbol_dict:
            related_rst_strs = []
        else:
            related_symbols = bfunc_symbol_dict[signature.id]
            related_rsts = [ restriction for restriction in restrictions.restrictions if restriction.symbol in related_symbols ]
            related_rst_strs = [ f'{restriction.restriction}' for restriction in related_rsts ]

        # Create Bfunc object
        bfunc = Bfunc(
            id=signature.id,
            parameters=signature.parameters,
            semantics=signature.semantics,
            implementation=implementation,
            restrictions=related_rst_strs
        )
        
        bfuncs.append(bfunc)
    
    # Create and return Template object
    return Template(
        intent=intent_and_semantics.intent,
        semantics=intent_and_semantics.semantics,
        structure=structure_and_signatures.structure,
        bfuncs=bfuncs
    )
            
def _dump_template(template: Template, template_dir: Path) -> None:
    
    # Create output file path
    output_file = template_dir / TEMPLATE_JSON_FILE_NAME
    
    # Use json.dump to directly serialize object and write to file
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(template.model_dump(), f, indent=2, ensure_ascii=False)
        
    log_info(LOGGER_NAME, f"Template saved to {output_file}")
