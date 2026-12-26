from __future__ import annotations

import logging
import math
import random
import time
from pathlib import Path
from typing import Any

from jinja2 import Environment
from lark import Lark

from ...invention import (
    BG_LOGIC_PRODS,
    BG_NUM_CMP_PRODS,
    BG_NUM_CMP_TERMINALS,
    BG_STR_CMP_PRODS,
    BG_STR_CMP_TERMINALS,
    BODY_GRAMMAR,
    STRUCTURE_GRAMMAR,
)
from ...invention.inventor import MAX_REIMAGINE_ROLLBACK, MAX_REWRITE_ROLLBACK
from ...invention.inventor.llm_history import HistorySession, Message
from ...invention.inventor.prompts import (
    PHASE1_DUPLICATE_ERROR_PROMPT,
    PHASE1_USER_PROMPT_TEMPLATE,
    PHASE2_INCOMPLETE_RESPONSE_PROMPT,
    PHASE2_ROLLBACK_PROMPT_TEMPLATE,
    PHASE2_SEMANTIC_ERROR_PROMPT_TEMPLATE,
    PHASE2_SYNTAX_ERROR_PROMPT_TEMPLATE,
    PHASE2_USER_PROMPT_TEMPLATE,
    PHASE3_CONSISTENCY_ERROR_PROMPT_TEMPLATE,
    PHASE3_SEMANTIC_CHECK_FIELD_MUTUALLY_EXCLUSIVE_PROMPT,
    PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
    PHASE3_SYNTAX_ERROR_PROMPT_TEMPLATE,
    PHASE3_USER_PROMPT_TEMPLATE,
    STRUCTURED_OUTPUT_ERROR_PROMPT,
)
from ...invention.inventor.responses import (
    BfuncImplementationWithCheck,
    BfuncSignature,
    IntentAndSemantics,
    StructureAndSignatures,
    Template,
)
from ...invention.inventor.similarity_check import SIMILARITY_MODEL, SemanticSimilarityChecker
from . import generation_io, llm_agent
from .generation_io import GenerationResult
from .grammar import CONCRETE_BODY_GRAMMAR
from .llm_usage import merge_token_usage, renumber_request_history, timing_summary
from .prompts import PHASE4_PROMPT_TEMPLATE
from .templates import (
    SymbolInstantiations,
    build_body_grammar,
    build_symbolic_template,
    extract_symbols,
    instantiate_template,
    template_key,
    validate_concrete_template,
    validate_implementations,
    validate_instantiations,
    validate_structure_and_signatures,
)


LOGGER = logging.getLogger(__name__)
CONTEXT_RETRY_REDUCTION = 0.05


class MinimumContextSizeError(RuntimeError):
    """Even one CSV row exceeds the model's context window."""


class LLMGenerator:
    def __init__(self, input_dir: Path, context_sequence: Path) -> None:
        self.environment_statement = (input_dir / "environment_statement.txt").read_text(encoding="utf-8").strip()
        schema = generation_io.load_context_definitions(input_dir)
        self.context_schema = schema
        self.few_shots = generation_io.load_few_shots(input_dir)
        self.prompt_data = generation_io.load_prompt_data(context_sequence)
        self.predicate_grammar = build_body_grammar(schema, BODY_GRAMMAR)
        self.str_cmp_terminals = build_body_grammar(schema, BG_STR_CMP_TERMINALS)
        self.num_cmp_terminals = build_body_grammar(schema, BG_NUM_CMP_TERMINALS)
        concrete_grammar = build_body_grammar(schema, CONCRETE_BODY_GRAMMAR)
        self.structure_parser = Lark(STRUCTURE_GRAMMAR, parser="earley", propagate_positions=True, ambiguity="resolve")
        self.symbolic_body_parser = Lark(self.predicate_grammar, parser="earley", ambiguity="resolve")
        self.concrete_body_parser = Lark(concrete_grammar, parser="earley", ambiguity="resolve")
        self.row_limit = len(self.prompt_data.rows)
        self.context_retry_step = math.ceil(self.row_limit * CONTEXT_RETRY_REDUCTION)
        self.accepted_semantics: list[str] = []
        self.accepted_template_ids: dict[tuple[str, tuple[str, ...]], int] = {}
        LOGGER.info("Loaded %s contexts from %s.", self.row_limit, context_sequence.name)
        LOGGER.info(
            "Loading %s for similarity checking. If not cached, the model will be downloaded from Hugging Face.",
            SIMILARITY_MODEL,
        )
        self.similarity_checker = SemanticSimilarityChecker()

    def generate(
        self,
        constraint_id: int,
        deadline: float,
    ) -> GenerationResult:
        session = llm_agent.GenerationSession(deadline)
        start_time = time.time()

        # Reimagine starts a new conversation when a complete template is a duplicate.
        for attempt in range(MAX_REIMAGINE_ROLLBACK):
            if attempt:
                LOGGER.info("Reimagine: restarting Phase 1 after a duplicate template.")
                session.start_new_conversation()
            LOGGER.info("Phase 1/4 for constraint %s: generating intent and semantics", constraint_id)
            phase1_history = HistorySession(name="intent_and_semantics")
            intent_and_semantics = session.request_phase(
                history_session=phase1_history,
                response_model=IntentAndSemantics,
                initial_prompt=self._render_phase1_prompt(),
                validate=self._validate_semantics,
                schema_error_prompt=STRUCTURED_OUTPUT_ERROR_PROMPT,
            )
            phase1_history.mark_accepted_output(intent_and_semantics)
            symbolic_template, accepted_messages = self._synthesize_template(
                constraint_id, session, intent_and_semantics, phase1_history.accepted_exchange()
            )
            duplicate_id = self.accepted_template_ids.get(template_key(symbolic_template))
            if duplicate_id is None:
                break
            session.request_history[-1].update(status="duplicate", duplicate_with=duplicate_id)
        else:
            raise session.failure(
                f"Generated duplicate templates in all {MAX_REIMAGINE_ROLLBACK} rounds.",
            )

        symbols = extract_symbols(symbolic_template)
        if symbols:
            instantiations = self._instantiate_parameters(constraint_id, session, symbolic_template, symbols, accepted_messages)
        else:
            LOGGER.info("Phase 4/4 for constraint %s: no symbolic thresholds to instantiate", constraint_id)
            instantiations = SymbolInstantiations(instantiations=[])
        concrete_template = instantiate_template(symbolic_template, instantiations)
        validation_error = validate_concrete_template(
            concrete_template,
            self.concrete_body_parser,
            self.structure_parser,
        )
        if validation_error is not None:
            raise session.failure(
                f"LLM generated an incompatible concrete constraint for run {constraint_id}: {validation_error}",
            )
        return GenerationResult(
            symbolic_template=symbolic_template,
            concrete_template=concrete_template,
            instantiations=instantiations,
            data_rows_provided=self.row_limit if symbols else 0,
            llm_attempts=len(session.request_history),
            generation_seconds=time.time() - start_time,
            token_usage=session.token_usage,
            request_history=renumber_request_history(session.request_history),
        )

    def register_successful_template(self, constraint_id: int, template: Template) -> None:
        self.accepted_semantics.append(template.semantics)
        self.accepted_template_ids[template_key(template)] = constraint_id

    def _synthesize_template(
        self,
        constraint_id: int,
        session: llm_agent.GenerationSession,
        intent_and_semantics: IntentAndSemantics,
        phase1_messages: list[Message],
    ) -> tuple[Template, list[Message]]:
        # Rewrite resumes Phase 2 with the reason from Phase 3.
        phase2_history = HistorySession.from_seed("structure_and_signatures", phase1_messages)
        rollback_reason = None
        for _ in range(MAX_REWRITE_ROLLBACK):
            if rollback_reason is not None:
                LOGGER.info("Rewrite: returning to Phase 2 because Phase 3 could not implement the predicates.")
            LOGGER.info("Phase 2/4 for constraint %s: generating structure and bfunc signatures", constraint_id)
            structure_and_signatures = session.request_phase(
                history_session=phase2_history,
                response_model=StructureAndSignatures,
                initial_prompt=self._render_phase2_prompt(rollback_reason),
                validate=self._validate_structure_and_signatures,
                schema_error_prompt=STRUCTURED_OUTPUT_ERROR_PROMPT,
            )
            phase2_history.mark_accepted_output(structure_and_signatures)
            LOGGER.info("Phase 3/4 for constraint %s: generating symbolic bfunc implementations", constraint_id)
            phase3_history = HistorySession.from_seed(
                "symbolic_implementations", [*phase1_messages, *phase2_history.accepted_exchange()]
            )
            signatures = structure_and_signatures.signatures
            assert signatures is not None
            implementations = session.request_phase(
                history_session=phase3_history,
                response_model=BfuncImplementationWithCheck,
                initial_prompt=self._render_phase3_prompt(),
                validate=lambda result: self._validate_implementations(result, signatures),
                schema_error_prompt=STRUCTURED_OUTPUT_ERROR_PROMPT,
            )
            if implementations.reason is None:
                phase3_history.mark_accepted_output(implementations)
                template = build_symbolic_template(intent_and_semantics, structure_and_signatures, implementations)
                return template, [*phase3_history.seed_messages, *phase3_history.accepted_exchange()]
            rollback_reason = implementations.reason.strip()
            session.request_history[-1].update(status="cannot_implement", error=rollback_reason)
        raise session.failure(
            f"Could not implement predicates after {MAX_REWRITE_ROLLBACK} rounds: {rollback_reason}",
        )

    def _instantiate_parameters(
        self,
        constraint_id: int,
        session: llm_agent.GenerationSession,
        template: Template,
        symbols: list[str],
        accepted_messages: list[Message],
    ) -> SymbolInstantiations:
        while True:
            LOGGER.info(
                "Phase 4/4 for constraint %s: instantiating %s using %s contexts",
                constraint_id,
                ", ".join(symbols),
                self.row_limit,
            )
            try:
                # After truncation, discard the previous CSV and any feedback about it.
                return session.request_phase(
                    history_session=HistorySession.from_seed("symbol_instantiations", accepted_messages),
                    response_model=SymbolInstantiations,
                    initial_prompt=self._render_phase4_prompt(template, symbols, self.row_limit),
                    validate=lambda result: validate_instantiations(result, symbols),
                    data_rows_requested=self.row_limit,
                )
            except llm_agent.ContextLimitError as exc:
                if self.row_limit == 1:
                    raise MinimumContextSizeError("The model rejected even a one-row data prompt.") from exc
                self.row_limit = max(1, self.row_limit - self.context_retry_step)
                LOGGER.warning("Model context limit reached. Retrying Phase 4 with %s rows.", self.row_limit)

    def _validate_semantics(self, result: IntentAndSemantics) -> llm_agent.ValidationFeedback | None:
        duplicate = self.similarity_checker.find_duplicate(result.semantics, self.accepted_semantics)
        if duplicate is None:
            return None
        prompt = Environment(trim_blocks=True, lstrip_blocks=True).from_string(PHASE1_DUPLICATE_ERROR_PROMPT)
        return llm_agent.ValidationFeedback(
            error=f"The generated semantics is too similar to an existing constraint: {duplicate}",
            prompt=prompt.render(existing_semantics=duplicate),
        )

    def _validate_structure_and_signatures(self, result: StructureAndSignatures) -> llm_agent.ValidationFeedback | None:
        error = validate_structure_and_signatures(result, self.structure_parser)
        if error is None:
            return None
        if error.kind == "empty":
            return llm_agent.ValidationFeedback(error=error.message, prompt=None)
        if error.kind == "response":
            return llm_agent.ValidationFeedback(error=error.message, prompt=PHASE2_INCOMPLETE_RESPONSE_PROMPT)
        template = PHASE2_SYNTAX_ERROR_PROMPT_TEMPLATE if error.kind == "syntax" else PHASE2_SEMANTIC_ERROR_PROMPT_TEMPLATE
        prompt = Environment(trim_blocks=True, lstrip_blocks=True).from_string(template)
        return llm_agent.ValidationFeedback(error=error.message, prompt=prompt.render(error_message=error.message))

    def _validate_implementations(
        self, result: BfuncImplementationWithCheck, signatures: list[BfuncSignature]
    ) -> str | llm_agent.ValidationFeedback | None:
        error = validate_implementations(result, signatures, self.symbolic_body_parser)
        if error is None:
            return None
        if error.kind == "response":
            return llm_agent.ValidationFeedback(error=error.message, prompt=PHASE3_SEMANTIC_CHECK_FIELD_MUTUALLY_EXCLUSIVE_PROMPT)
        if error.kind in ("syntax", "consistency"):
            feedback = PHASE3_SYNTAX_ERROR_PROMPT_TEMPLATE if error.kind == "syntax" else PHASE3_CONSISTENCY_ERROR_PROMPT_TEMPLATE
            template = Environment(trim_blocks=True, lstrip_blocks=True).from_string(feedback)
            prompt = template.render(
                error_message=error.message,
                include_unit_reminder=True,
                response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
            )
            return llm_agent.ValidationFeedback(error=error.message, prompt=prompt)
        return error.message

    def _render_phase1_prompt(self) -> str:
        return Environment(trim_blocks=True, lstrip_blocks=True).from_string(PHASE1_USER_PROMPT_TEMPLATE).render(
            environment_statement=self.environment_statement,
            context_schema=self.context_schema,
            existing_semantics=random.sample(
                self.accepted_semantics,
                k=len(self.accepted_semantics),
            ),
            examples=self.few_shots,
        )

    def _render_phase2_prompt(self, rollback_reason: str | None = None) -> str:
        env = Environment(trim_blocks=True, lstrip_blocks=True)
        if rollback_reason is not None:
            return env.from_string(PHASE2_ROLLBACK_PROMPT_TEMPLATE).render(rollback_reason=rollback_reason)
        return env.from_string(PHASE2_USER_PROMPT_TEMPLATE).render(
            structure_grammar=STRUCTURE_GRAMMAR,
            examples=self.few_shots,
        )

    def _render_phase3_prompt(self) -> str:
        return Environment(trim_blocks=True, lstrip_blocks=True).from_string(PHASE3_USER_PROMPT_TEMPLATE).render(
            is_llm_direct=True,
            response_prompt=PHASE3_SEMANTIC_CHECK_RESPONSE_PROMPT,
            bg_logic_prods=BG_LOGIC_PRODS.strip(),
            bg_str_cmp_prods=BG_STR_CMP_PRODS.strip(),
            bg_str_cmp_terminals=self.str_cmp_terminals.strip(),
            bg_num_cmp_prods=BG_NUM_CMP_PRODS.strip(),
            bg_num_cmp_terminals=self.num_cmp_terminals.strip(),
            examples=self.few_shots,
        )

    def _render_phase4_prompt(self, template: Template, symbols: list[str], row_limit: int) -> str:
        return Environment(trim_blocks=True, lstrip_blocks=True).from_string(PHASE4_PROMPT_TEMPLATE).render(
            constraint_template=template,
            symbols=symbols,
            context_sequence=self.prompt_data.render_csv(row_limit),
        )


def generate_constraints(
    input_dir: Path,
    context_sequence: Path,
    num_attempts: int,
    output_dir: Path,
) -> dict[str, Any]:
    model_settings = llm_agent.model_settings()
    generated = generation_io.prepare_output(output_dir)
    report: dict[str, Any] = {
        "method": "LLM",
        "scenario": input_dir.name,
        "data_file": generation_io.repo_relative_path(context_sequence),
        "output_dir": generation_io.repo_relative_path(output_dir),
        "generated_dir": "generated",
        "requested_runs": num_attempts,
        "similarity_check": True,
        "constraint_timeout_seconds": llm_agent.REQUEST_TIMEOUT_SECONDS,
        "token_usage": {},
        "constraints": [],
    }
    generated_path = Path(report["output_dir"]) / report["generated_dir"]
    LOGGER.info("LLM-Direct is using %s for the %s scenario.", model_settings["model"], input_dir.name)
    generator = LLMGenerator(input_dir, context_sequence)
    for constraint_id in range(1, num_attempts + 1):
        constraint_start_time = time.time()
        constraint_deadline = time.monotonic() + llm_agent.REQUEST_TIMEOUT_SECONDS
        LOGGER.info(
            "LLM-Direct synthesis attempt %s/%s with a %ss deadline",
            constraint_id,
            num_attempts,
            llm_agent.REQUEST_TIMEOUT_SECONDS,
        )
        try:
            result = generator.generate(constraint_id, deadline=constraint_deadline)
            result.generation_seconds = time.time() - constraint_start_time
        except MinimumContextSizeError:
            raise
        except Exception as exc:
            token_usage = getattr(exc, "token_usage", {})
            request_history = renumber_request_history(getattr(exc, "request_history", []))
            LOGGER.exception("Generation failed for LLM constraint %s", constraint_id)
            generation_seconds = time.time() - constraint_start_time
            report["constraints"].append(
                {
                    "constraint_id": constraint_id,
                    "status": "generation_failed",
                    "model_settings": model_settings,
                    "data_rows_requested": request_history[-1].get("data_rows_requested", 0) if request_history else 0,
                    "llm_attempts": len(request_history),
                    "generation_seconds": generation_seconds,
                    **timing_summary(request_history, generation_seconds),
                    "token_usage": token_usage,
                    "requests": request_history,
                    "generation_error": str(exc),
                }
            )
            report["token_usage"] = merge_token_usage(report["token_usage"], token_usage)
            continue

        record = generation_io.save_constraint(input_dir, generated, constraint_id, result, model_settings)
        if record["status"] == "converted":
            generator.register_successful_template(constraint_id, result.symbolic_template)
            LOGGER.info(
                "Constraint %s synthesized in %.2fs and saved under %s.",
                constraint_id, result.generation_seconds, generated_path,
            )
        report["constraints"].append(record)
        report["token_usage"] = merge_token_usage(report["token_usage"], result.token_usage)

    report["successful_constraints"] = sum(item["status"] == "converted" for item in report["constraints"])
    report["effective_data_row_limit"] = generator.row_limit
    generation_io.write_report(generated, report)
    LOGGER.info("Run summary saved to %s.", generated_path / "analysis_report.json")
    return report
