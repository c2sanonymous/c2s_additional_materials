from __future__ import annotations

import re
from typing import Any, Literal, NamedTuple

from lark import Lark
from pydantic import BaseModel, Field

from ...invention.inventor.responses import (
    Bfunc,
    BfuncImplementationWithCheck,
    BfuncSignature,
    IntentAndSemantics,
    StructureAndSignatures,
    Template,
)
from ...invention.inventor.validators.semantic_validator import (
    validate_predicate_consistency,
    validate_signature_consistency,
    validate_variable_scope,
)
from ...invention.inventor.validators.syntactic_validator import parse_predicate, parse_predicates, parse_structure


SYMBOL_PATTERN = re.compile(r"\b[NS]THRESHOLD\d+\b")


class SymbolValue(BaseModel):
    symbol: str = Field(..., description="The symbol name, e.g., NTHRESHOLD1 or STHRESHOLD1.")
    value: float | str = Field(..., description="The concrete value assigned to the symbol.")


class SymbolInstantiations(BaseModel):
    instantiations: list[SymbolValue] = Field(..., description="Concrete assignments for all symbols.")


class StructureValidationError(NamedTuple):
    kind: Literal["empty", "response", "syntax", "semantic"]
    message: str


class ImplementationValidationError(NamedTuple):
    kind: Literal["response", "syntax", "consistency"]
    message: str


def build_body_grammar(context_definitions: dict[str, Any], grammar: str) -> str:
    string_fields = [
        name for name, info in context_definitions["fields"].items() if info["type"] == "str"
    ]
    numeric_fields = [
        name
        for name, info in context_definitions["fields"].items()
        if info["type"] in {"int", "float"}
    ]
    string_regex = "|".join(re.escape(name) for name in sorted(string_fields, key=len, reverse=True))
    numeric_regex = "|".join(re.escape(name) for name in sorted(numeric_fields, key=len, reverse=True))
    return grammar.format(
        str_field_name_regex=string_regex,
        num_field_name_regex=numeric_regex,
    )


def template_key(template: Template) -> tuple[str, tuple[str, ...]]:
    predicates = sorted(template.bfuncs, key=lambda predicate: predicate.id)
    return template.structure.strip(), tuple(predicate.implementation for predicate in predicates)


def validate_concrete_template(template: Template, body_parser: Lark, structure_parser: Lark) -> str | None:
    structure_and_signatures = StructureAndSignatures(
        structure=template.structure,
        signatures=[BfuncSignature.model_validate(bfunc, from_attributes=True) for bfunc in template.bfuncs],
    )
    error = validate_structure_and_signatures(structure_and_signatures, structure_parser)
    if error is not None:
        return error.message

    for bfunc in template.bfuncs:
        if bfunc.restrictions:
            return f"{bfunc.id} has restrictions; LLM constraints must have none."
        tree = parse_predicate(body_parser, bfunc)
        if isinstance(tree, str):
            return tree
    return None


def validate_structure_and_signatures(
    result: StructureAndSignatures,
    structure_parser: Lark,
) -> StructureValidationError | None:
    if result.is_incomplete():
        return StructureValidationError("response", "Phase 2 returned an incomplete structure and signature list.")
    if result.structure is None or result.signatures is None:
        return StructureValidationError("empty", "Phase 2 returned no structure or no predicate signatures.")
    tree = parse_structure(structure_parser, result.structure)
    if isinstance(tree, str):
        return StructureValidationError("syntax", tree)
    error = validate_variable_scope(tree)
    if error is None:
        error = validate_signature_consistency(tree, result.signatures)
    if error is not None:
        return StructureValidationError("semantic", error)
    return None


def validate_implementations(
    result: BfuncImplementationWithCheck,
    signatures: list[BfuncSignature],
    body_parser: Lark,
) -> ImplementationValidationError | None:
    if result.reason is not None:
        if result.bodies is not None or not result.reason.strip():
            return ImplementationValidationError("response", "Return either the predicate bodies or a non-empty reason for revising the structure.")
        return None
    if not result.bodies:
        return ImplementationValidationError("response", "Provide all predicate bodies or specify why they cannot be implemented.")
    predicates = parse_predicates(body_parser, result.bodies)
    if isinstance(predicates, str):
        return ImplementationValidationError("syntax", predicates)
    error = validate_predicate_consistency(signatures, predicates)
    return ImplementationValidationError("consistency", error) if error is not None else None


def build_symbolic_template(
    intent_and_semantics: IntentAndSemantics,
    structure_and_signatures: StructureAndSignatures,
    implementations: BfuncImplementationWithCheck,
) -> Template:
    assert structure_and_signatures.signatures is not None
    assert implementations.bodies is not None
    implementation_by_id = {body.id: body.implementation for body in implementations.bodies}
    return Template(
        intent=intent_and_semantics.intent,
        semantics=intent_and_semantics.semantics,
        structure=structure_and_signatures.structure or "",
        bfuncs=[
            Bfunc(
                id=signature.id,
                parameters=signature.parameters,
                semantics=signature.semantics,
                implementation=implementation_by_id[signature.id],
                restrictions=[],
            )
            for signature in structure_and_signatures.signatures
        ],
    )


def extract_symbols(template: Template) -> list[str]:
    symbols: set[str] = set()
    for bfunc in template.bfuncs:
        symbols.update(SYMBOL_PATTERN.findall(bfunc.implementation))
    return sorted(symbols, key=lambda value: (value[0], int(re.search(r"\d+", value).group(0))))


def instantiate_template(template: Template, instantiations: SymbolInstantiations) -> Template:
    values = {item.symbol: item.value for item in instantiations.instantiations}
    concrete_bfuncs = []
    for bfunc in template.bfuncs:
        implementation = bfunc.implementation
        for symbol, value in values.items():
            replacement = repr(value) if symbol.startswith("S") else _format_numeric_value(value)
            implementation = re.sub(rf"\b{re.escape(symbol)}\b", replacement, implementation)
        concrete_bfuncs.append(
            Bfunc(
                id=bfunc.id,
                parameters=bfunc.parameters,
                semantics=bfunc.semantics,
                implementation=implementation,
                restrictions=[],
            )
        )
    return Template(
        intent=template.intent,
        semantics=template.semantics,
        structure=template.structure,
        bfuncs=concrete_bfuncs,
    )


def _format_numeric_value(value: float | str) -> str:
    if isinstance(value, str):
        float(value)
        return value
    return repr(float(value))


def validate_instantiations(result: SymbolInstantiations, symbols: list[str]) -> str | None:
    expected = set(symbols)
    actual = {item.symbol for item in result.instantiations}
    if actual != expected:
        return f"The instantiated symbols do not match. Expected {sorted(expected)}, got {sorted(actual)}."
    for item in result.instantiations:
        if item.symbol.startswith("N"):
            try:
                float(item.value)
            except (TypeError, ValueError):
                return f"{item.symbol} must be numeric, but got {item.value!r}."
        elif not isinstance(item.value, str):
            return f"{item.symbol} must be a string, but got {item.value!r}."
    return None
