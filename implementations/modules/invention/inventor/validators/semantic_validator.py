from __future__ import annotations

from typing import TYPE_CHECKING

from lark import Tree

from ..llm_history import HistorySession
from ..responses import BfuncBody, BfuncImplementationWithCheck, BfuncSignature

if TYPE_CHECKING:
    from agno.agent import Agent

    from .unit_analyzer import UnitAnalyzer


def _variable_name(node: Tree) -> str:
    return f"v{node.children[0]}"


def _predicate_call(node: Tree) -> tuple[str, list[str]]:
    predicate_id, arguments = node.children
    return f"bfunc{predicate_id}", [_variable_name(arg) for arg in arguments.children]


def validate_variable_scope(tree: Tree) -> str | None:
    """Check that every argument is bound by a quantifier enclosing the call."""

    def visit(node: Tree, scope: set[str]) -> str | None:
        if node.data in {"prod_forall", "prod_exists"}:
            variable, formula = node.children
            return visit(formula, scope | {_variable_name(variable)})
        if node.data == "prod_bfunc_signature":
            predicate_id, arguments = _predicate_call(node)
            unbound = set(arguments) - scope
            if unbound:
                return f"{predicate_id} uses unbound variables: {', '.join(sorted(unbound))}."
            return None
        for child in node.children:
            if isinstance(child, Tree):
                error = visit(child, scope)
                if error:
                    return error
        return None

    return visit(tree, set())


def validate_signature_consistency(tree: Tree, signatures: list[BfuncSignature]) -> str | None:
    """Check predicate IDs and ordered arguments against the declared signatures."""
    declared = {}
    for signature in signatures:
        if signature.id in declared:
            return f"Provide only one signature for {signature.id}."
        declared[signature.id] = signature.parameters

    # Collect predicate calls by ID.
    calls = dict(
        _predicate_call(node)
        for node in tree.iter_subtrees_topdown()
        if node.data == "prod_bfunc_signature"
    )
    for predicate_id, arguments in calls.items():
        if predicate_id not in declared:
            return f"No signature was declared for {predicate_id}."
        if arguments != declared[predicate_id]:
            return f"{predicate_id} uses {arguments} but its signature declares {declared[predicate_id]}."
    unused = declared.keys() - calls.keys()
    if unused:
        return f"Signatures not used in the structure: {', '.join(sorted(unused))}."
    return None


def validate_predicate_consistency(
    signatures: list[BfuncSignature],
    predicates: list[tuple[str, Tree]],
) -> str | None:
    """Check that each predicate has one implementation using only its declared variables."""
    parameters = {signature.id: set(signature.parameters) for signature in signatures}
    seen = set()
    for predicate_id, tree in predicates:
        if predicate_id not in parameters:
            return f"No signature was declared for {predicate_id}."
        if predicate_id in seen:
            return f"Provide only one implementation for {predicate_id}."
        seen.add(predicate_id)

        used = {
            f"v{node.children[0]}"
            for node in tree.iter_subtrees()
            if node.data in {"prod_num_field", "prod_str_field"}
        }
        undeclared = used - parameters[predicate_id]
        if undeclared:
            return f"{predicate_id} uses variables not declared in its signature: {', '.join(sorted(undeclared))}."

    missing = parameters.keys() - seen
    if missing:
        return f"Missing implementations for {', '.join(sorted(missing))}."
    return None


def validate_predicate_semantics(
    signatures: list[BfuncSignature],
    bodies: list[BfuncBody],
    analyzer: UnitAnalyzer,
    agno_agent: Agent,
    predicates: list[tuple[str, Tree]],
    candidate_output: BfuncImplementationWithCheck | None = None,
    phase3_history: HistorySession | None = None,
) -> tuple[bool, str | None, int]:
    """Check predicate consistency and units, returning success, errors, and the number of checks passed."""
    error = validate_predicate_consistency(signatures, predicates)
    if error is not None:
        return False, error, 0

    semantics = {sign.id: sign.semantics for sign in signatures}
    implementations = {body.id: body.implementation for body in bodies}
    unit_history = None
    if phase3_history is not None and candidate_output is not None:
        unit_history = HistorySession.from_seed(
            name="unit",
            messages=[
                *phase3_history.seed_messages,
                *phase3_history.candidate_exchange(candidate_output),
            ],
        )

    errors = []
    for bfunc_id, tree in predicates:
        success, error = analyzer.analyze(
            agno_agent,
            bfunc_id,
            tree,
            semantics[bfunc_id],
            implementations[bfunc_id],
            history_session=unit_history,
        )
        if not success:
            errors.append(error)

    if errors:
        return False, "\n".join(errors), 1
    return True, None, 2


def validate_restriction_consistency(restrictions: list[tuple[str, Tree]]) -> str | None:
    """Check that each symbol has at most one restriction and matches its expression."""
    seen = set()
    errors = []
    for symbol, tree in restrictions:
        if symbol in seen:
            errors.append(f"Provide at most one restriction for {symbol}.")
        seen.add(symbol)

        # The restriction grammar allows exactly one symbol per expression.
        symbol_node = next(
            node for node in tree.iter_subtrees() if node.data in {"prod_num_symbol", "prod_str_symbol"}
        )
        actual_symbol = "".join(symbol_node.children)
        if actual_symbol != symbol:
            errors.append(f"The restriction for {symbol} uses {actual_symbol}. The expression must use {symbol}.")

    return "\n".join(errors) if errors else None
