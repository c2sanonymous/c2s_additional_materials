from lark import Lark, Transformer, Tree, UnexpectedCharacters, UnexpectedInput, UnexpectedToken

from ..responses import Bfunc, BfuncBody, SymbolRestriction


class _StructureTransformer(Transformer):
    """Remove grammar wrappers while preserving quantifiers, connectives and calls."""

    def __default__(self, data, children, meta):
        if data in {
            "structure", "prod_structure_expr", "prod_or_expr", "prod_and_expr",
            "prod_not_expr", "prod_atom_expr", "prod_paren", "prod_bfunc",
        }:
            return children[0]
        return Tree(data, children, meta)


def parse_structure(parser: Lark, structure: str) -> Tree | str:
    """Return the normalized syntax tree or the parser's diagnostic."""
    try:
        return _StructureTransformer().transform(parser.parse(structure))
    except UnexpectedInput as exc:
        return f"Structure syntax error: {exc}"


def parse_predicate(parser: Lark, predicate: BfuncBody | Bfunc) -> Tree | str:
    try:
        return parser.parse(predicate.implementation)
    except UnexpectedInput as exc:
        return f"{predicate.id} implementation is not valid under the required grammar: {exc}"


def parse_predicates(parser: Lark, bodies: list[BfuncBody]) -> list[tuple[str, Tree]] | str:
    """Collect syntax errors and preserve duplicate IDs for the consistency check."""
    predicates = []
    errors = []
    for body in bodies:
        tree = parse_predicate(parser, body)
        if isinstance(tree, str):
            errors.append(tree)
        else:
            predicates.append((body.id, tree))
    return "\n".join(errors) if errors else predicates


def parse_restrictions(parser: Lark, restrictions: list[SymbolRestriction]) -> list[tuple[str, Tree]] | str:
    """Preserve duplicate entries so the consistency check can report them."""
    parsed = []
    errors = []
    for restriction in restrictions:
        expression = restriction.restriction
        try:
            tree = parser.parse(expression)
        except (UnexpectedCharacters, UnexpectedToken) as exc:
            if isinstance(exc, UnexpectedCharacters):
                message = f"Unexpected character: '{exc.char}'"
            else:
                message = f"Expected: {', '.join(exc.expected)}\nFound: {exc.token}"
            errors.append(
                f"Syntax Error for {restriction.symbol}:\n{message}\n"
                f"Location: Line {exc.line}, Column {exc.column}\n"
                f"Context: {exc.get_context(expression, span=len(expression))}"
            )
        except UnexpectedInput as exc:
            errors.append(
                f"Syntax Error for {restriction.symbol}:\nError occurred during parsing: {exc}\n"
                f"Location: Line 1, Column 1\nContext: {expression}"
            )
        else:
            parsed.append((restriction.symbol, tree))
    return "\n".join(errors) if errors else parsed
