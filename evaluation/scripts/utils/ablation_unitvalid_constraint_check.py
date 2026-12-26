from __future__ import annotations

import argparse
import getpass
import json
import os
import re
import sys
import tomllib
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any, Optional

from agno.agent import Agent
from agno.models.openai.like import OpenAILike
from jinja2 import Environment
from lark import Lark, Token, Transformer, Tree, UnexpectedCharacters, UnexpectedToken
from pint import Quantity, UnitRegistry
from pydantic import BaseModel, ConfigDict


ROOT = Path(__file__).resolve().parents[2]
INPUT_MODELS = ("deepseek_v3_2", "deepseek_v4_1_flash")
DEEPSEEK_URL = "https://api.deepseek.com"


class DeepSeekRequestError(RuntimeError):
    """The service could not complete a unit query."""




# ----- Structure Grammar -----

STRUCTURE_GRAMMAR = """
?start: structure

structure: implies_expr                                     -> prod_structure_expr

implies_expr: or_expr "implies" implies_expr                -> prod_implies
        | or_expr                                           -> prod_or_expr

or_expr: and_expr "or" or_expr                              -> prod_or
        | and_expr                                          -> prod_and_expr

and_expr: not_expr "and" and_expr                           -> prod_and
        | not_expr                                          -> prod_not_expr

not_expr: "not" not_expr                                    -> prod_not
        | atom_expr                                         -> prod_atom_expr

atom_expr: "forall" variable "in dataset" "(" structure ")" -> prod_forall
        | "exists" variable "in dataset" "(" structure ")"  -> prod_exists
        | "(" structure ")"                                 -> prod_paren
        | bfunc_signature                                   -> prod_bfunc

variable: "v" NATURAL                                       -> prod_variable
bfunc_signature: "bfunc" NATURAL "(" variable_list ")"      -> prod_bfunc_signature
variable_list: variable ("," variable)*                     -> prod_variable_list

NATURAL: /0|[1-9]\\d*/

%import common.WS
%ignore WS
"""

# ----- Body Grammar -----

BG_LOGIC_PRODS = """
?start: body

body: implies_expr                                      -> prod_body_expr

implies_expr: or_expr "->" implies_expr                 -> prod_body_implies
        | or_expr                                       -> prod_body_or_expr

or_expr: and_expr "||" or_expr                          -> prod_body_or
        | and_expr                                      -> prod_body_and_expr

and_expr: not_expr "&&" and_expr                        -> prod_body_and
        | not_expr                                      -> prod_body_not_expr

not_expr: "!" not_expr                                  -> prod_body_not
        | atom_expr                                     -> prod_body_atom_expr

atom_expr: "(" body ")"                                 -> prod_body_paren
        | _cmp_expr                                     -> prod_body_cmp_expr

_cmp_expr: str_cmp_expr
        | num_cmp_expr
"""

BG_STR_CMP_PRODS = """
str_cmp_expr: str_field STR_CMP_OP str_target_expr       -> prod_str_cmp_expr_1
        | str_target_expr STR_CMP_OP str_field           -> prod_str_cmp_expr_2

str_field: "v" NATURAL "." CUSTOM_STR_FIELD_NAME         -> prod_str_field

str_target_expr: ESCAPED_STRING                          -> prod_str_target_literal
        | STR_SYMBOL_PREFIX NATURAL                      -> prod_str_target_threshold
        | str_field                                      -> prod_str_target_field
"""

BG_NUM_CMP_PRODS = """
num_cmp_expr: num_expr NUM_CMP_OP num_target_expr        -> prod_num_cmp_expr_2
        | num_target_expr NUM_CMP_OP num_expr            -> prod_num_cmp_expr_1

num_expr: num_term "+" num_expr                          -> prod_num_add
        | num_term "-" num_expr                          -> prod_num_sub
        | num_term                                       -> prod_num_term_single

num_term: num_factor "\u00d7" num_term                   -> prod_num_mul
        | num_factor "\u00f7" num_term                   -> prod_num_div
        | num_factor "%" num_term                        -> prod_num_mod
        | num_factor                                     -> prod_num_factor_single

num_factor: "-" num_expr                                 -> prod_num_factor_neg
        | "(" num_expr ")"                               -> prod_num_factor_paren
        | math_func_expr                                 -> prod_num_factor_math_func
        | num_field                                      -> prod_num_factor_field
        | SIGNED_NUMBER                                  -> prod_num_factor_literal

math_func_expr: "abs" "(" num_expr ")"                   -> prod_math_func_abs
        | "sin" "(" num_expr ")"                         -> prod_math_func_sin
        | "asin" "(" num_expr ")"                        -> prod_math_func_asin
        | "cos" "(" num_expr ")"                         -> prod_math_func_cos
        | "acos" "(" num_expr ")"                        -> prod_math_func_acos
        | "tan" "(" num_expr ")"                         -> prod_math_func_tan
        | "atan" "(" num_expr ")"                        -> prod_math_func_atan
        | "atan2" "(" num_expr "," num_expr ")"          -> prod_math_func_atan2
        | "degrees" "(" num_expr ")"                     -> prod_math_func_degrees
        | "radians" "(" num_expr ")"                     -> prod_math_func_radians
        | "pow" "(" num_expr "," SIGNED_NUMBER ")"       -> prod_math_func_pow
        | "sqrt" "(" num_expr ")"                        -> prod_math_func_sqrt
        | "cbrt" "(" num_expr ")"                        -> prod_math_func_cbrt
        | "exp" "(" num_expr ")"                         -> prod_math_func_exp
        | "log" "(" num_expr ")"                         -> prod_math_func_log
        | "log10" "(" num_expr ")"                       -> prod_math_func_log10
        | "log1p" "(" num_expr ")"                       -> prod_math_func_log1p
        | "min" "(" num_expr "," num_expr ")"            -> prod_math_func_min
        | "max" "(" num_expr "," num_expr ")"            -> prod_math_func_max

num_field: "v" NATURAL "." CUSTOM_NUM_FIELD_NAME         -> prod_num_field

num_target_expr: num_target_term "+" num_target_expr     -> prod_num_target_add
        | num_target_term "-" num_target_expr            -> prod_num_target_sub
        | num_target_term                                -> prod_num_target_term

num_target_term: num_target_factor "\u00d7" num_target_term     -> prod_num_target_mul
        | num_target_factor "\u00f7" num_target_term            -> prod_num_target_div
        | num_target_factor "%" num_target_term                 -> prod_num_target_mod
        | num_target_factor                                     -> prod_num_target_factor

num_target_factor: NUM_SYMBOL_PREFIX NATURAL        -> prod_num_target_threshold
        | num_expr                                  -> prod_num_target_num_expr
        | "(" num_target_expr ")"                   -> prod_num_target_paren
        | "-" num_target_expr                       -> prod_num_target_neg
"""

# * Attention: When defining `NUM_CMP_OP`, ">=" and "<=" must be placed before ">" and "<"
BODY_GRAMMAR = (
    BG_LOGIC_PRODS
    + "\n"
    + BG_STR_CMP_PRODS
    + "\n"
    + BG_NUM_CMP_PRODS
    + "\n"
    + """
NATURAL: /0|[1-9]\\d*/
ESCAPED_STRING: "\'" (_STRING_ESC_INNER | /^/) "\'"

STR_CMP_OP: /==|!=/
STR_SYMBOL_PREFIX: /STHRESHOLD/
CUSTOM_STR_FIELD_NAME: /{str_field_name_regex}/

NUM_CMP_OP: /==|!=|<=|>=|<|>/
NUM_SYMBOL_PREFIX: /NTHRESHOLD/
CUSTOM_NUM_FIELD_NAME: /{num_field_name_regex}/

%import common._STRING_ESC_INNER
%import common.SIGNED_NUMBER
%import common.WS
%ignore WS
"""
)



class SasSyntaxError(Exception):
    def __init__(self, message: str, line: int, column: int, context: str):
        self.message = message
        self.line = line
        self.column = column
        self.context = context
        super().__init__(f"Structure Syntax Error:\n{message}\nLocation: Line {line}, Column {column}\nContext: {context}")

class ImplSemanticError(Exception):
    def __init__(self, message: str, id: str = None, line: int = None, column: int = None, context: str = None):
        self.message = message
        self.id = id
        self.line = line
        self.column = column
        self.context = context

        if id is not None and line is not None and column is not None and context is not None:
            super().__init__(f"Implementation Semantic Error for {id}:\n{message}\nLocation: Line {line}, Column {column}\nContext: {context}")
        else:
            super().__init__(f"Implementation Semantic Error:\n{message}")

Unit = dict[str, Fraction]


def parse_numeric_literal(value: str) -> int | float:
    """Parse a grammar numeric literal, including scientific notation."""
    try:
        return int(value)
    except ValueError:
        return float(value)


@dataclass
class FieldUnit:
    """Unit information for fields"""
    unit: Unit

    @classmethod
    def from_dict(cls, info: dict[str, Any]) -> 'FieldUnit':
        unit = {k: Fraction(v) for k, v in info['unit'].items()}
        return cls(unit=unit)

class UnitPower(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str
    power: str


LLMUnit = list[UnitPower]


class ConstantUnit(BaseModel):
    """Unit information for constants"""
    model_config = ConfigDict(extra="forbid")

    value: float | int
    unit: LLMUnit


class SymbolUnit(BaseModel):
    """Unit information for symbols"""
    model_config = ConfigDict(extra="forbid")

    name: str
    unit: LLMUnit


class Units(BaseModel):
    model_config = ConfigDict(extra="forbid")

    constants: list[ConstantUnit]
    symbols: list[SymbolUnit]

class UnitManager:

    def __init__(self, input_dir: Path, custom_prompt_template: str):
        self.field_units = self._load_field_units(input_dir)
        self.constant_units_map = {}  # Map from start_pos to ConstantUnit
        self.symbol_units = []

        # Initialize pint unit system
        self.ureg = UnitRegistry()

        # Define custom dimensions for id-like fields
        # These are dimensionless but have distinct "units" to prevent mixing
        self.ureg.define('record_id = [record_id]')  # For 'id' field
        self.ureg.define('group_id = [group_id]')    # For 'grpid' field

        self.Q_ = self.ureg.Quantity

        # Store custom prompt template for validation scenarios
        self.custom_prompt_template = custom_prompt_template

    def _load_field_units(self, input_dir: Path) -> dict[str, FieldUnit]:
        field_units = {}

        dataset_path = input_dir / 'context_schema.toml'
        with open(dataset_path, 'rb') as f:
            fields = tomllib.load(f)['context_definitions']['fields']
            for field_name, field_info in fields.items():
                if field_info['type'] in ['int', 'float']:
                    field_units[field_name] = FieldUnit.from_dict(field_info)
        return field_units

    def query_constant_and_symbol_units(
        self,
        agno_agent: Agent,
        tree: Tree,
        semantics: str,
        implementation: str,
    ) -> bool:
        # Clear old constant and symbol information
        self._reset()

        # Collect constants and symbols from tree
        const_nodes, symbols = self._collect_constants_and_symbols(tree)

        if len(const_nodes) == 0 and len(symbols) == 0:
            return True

        # Extract values for prompt (keep order)
        const_values = [value for _, value in const_nodes]

        # Render user prompt
        user_prompt = self._render_query_unit_prompt(const_values, symbols, semantics, implementation)

        try_times = 0
        while try_times < 5:
            # Update and call agent
            agno_agent.response_model = Units
            try:
                response = agno_agent.run(user_prompt, stream=False)
            except Exception as error:
                # A failed request cannot determine whether a template is unit-valid.
                raise DeepSeekRequestError(
                    f"DeepSeek unit query failed ({type(error).__name__})."
                ) from None
            units = response.content
            if not isinstance(units, Units):
                try_times += 1
                user_prompt = "Your output is not an expected json object, please fix it."
                continue

            # Check if the order of constants is consistent
            index = -1
            for i, (const_unit, const_value) in enumerate(zip(units.constants, const_values)):
                if const_unit.value != const_value:
                    index = i
                    break

            if index != -1:
                try_times += 1
                user_prompt = f'The {index}-th constant in your output is not consistent with the input, please fix it.'
                continue
            # Check if the number of symbols is consistent
            if len(units.symbols) != len(symbols):
                try_times += 1
                user_prompt = "The number of symbols in your output is not consistent with the input, please fix it."
                continue

            # Check if all returned symbol names are in the expected symbols list
            returned_symbol_names = {symbol.name for symbol in units.symbols}
            expected_symbol_names = set(symbols)
            if returned_symbol_names != expected_symbol_names:
                unexpected_symbols = returned_symbol_names - expected_symbol_names
                missing_symbols = expected_symbol_names - returned_symbol_names
                error_msg = "Symbol names in your output are not consistent with the input."
                if unexpected_symbols:
                    error_msg += f" Unexpected symbols: {unexpected_symbols}."
                if missing_symbols:
                    error_msg += f" Missing symbols: {missing_symbols}."
                error_msg += " Please fix it."
                try_times += 1
                user_prompt = error_msg
                continue

            invalid_unit_error = self._validate_unit_powers(units)
            if invalid_unit_error is not None:
                try_times += 1
                user_prompt = invalid_unit_error
                continue

            break

        # Check if units is still not a valid Units object after all retries
        if not isinstance(units, Units):
            return False

        # Build constant_units_map using start_pos as key
        for (start_pos, _), const_unit in zip(const_nodes, units.constants):
            self.constant_units_map[start_pos] = const_unit

        self.symbol_units = units.symbols

        return True

    def _validate_unit_powers(self, units: Units) -> str | None:
        for const_unit in units.constants:
            for unit_power in const_unit.unit:
                try:
                    Fraction(unit_power.power)
                except (ValueError, ZeroDivisionError):
                    return (
                        f"The unit power '{unit_power.power}' for unit '{unit_power.name}' is not a valid integer "
                        "or fraction string. Please fix it."
                    )
        for symbol_unit in units.symbols:
            for unit_power in symbol_unit.unit:
                try:
                    Fraction(unit_power.power)
                except (ValueError, ZeroDivisionError):
                    return (
                        f"The unit power '{unit_power.power}' for unit '{unit_power.name}' in symbol "
                        f"'{symbol_unit.name}' is not a valid integer or fraction string. Please fix it."
                    )
        return None

    def _reset(self) -> None:
        self.constant_units_map.clear()
        self.symbol_units.clear()

    def _collect_constants_and_symbols(self, tree: Tree) -> tuple[list[tuple[int, float | int]], list[str]]:
        """
        Collect constants and symbols from left to right

        Use const_token.start_pos to ensure left-to-right order

        Returns:
            - const_nodes: List of (start_pos, value) tuples for constants
            - symbols: List of symbol names (deduplicated, in left-to-right order)
        """
        const_nodes = []
        symbol_nodes = []

        for node in tree.iter_subtrees():
            if node.data == 'prod_num_factor_literal':
                assert len(node.children) == 1
                const_token = node.children[0]
                value = parse_numeric_literal(const_token.value)
                # Save (position, value) tuple - use token's start_pos directly
                const_nodes.append((const_token.start_pos, value))

            elif node.data == 'prod_num_target_threshold':
                assert len(node.children) == 2
                symbol_name = f"{node.children[0].value}{node.children[1].value}"
                # Save (position, symbol name) tuple, use position for deduplication
                symbol_nodes.append((node.meta.start_pos, symbol_name))

        # Sort by position
        const_nodes.sort(key=lambda x: x[0])

        # Symbols are also sorted by position, and deduplicated (keep first occurrence)
        symbol_nodes.sort(key=lambda x: x[0])
        symbols = []
        symbols_seen = set()
        for _, symbol_name in symbol_nodes:
            if symbol_name not in symbols_seen:
                symbols.append(symbol_name)
                symbols_seen.add(symbol_name)

        return const_nodes, symbols

    def _render_query_unit_prompt(self, consts: list[float | int], symbols: list[str], semantics: str, implementation: str) -> str:
        env = Environment(trim_blocks=True, lstrip_blocks=True)

        user_prompt_template = env.from_string(self.custom_prompt_template)
        field_units = [
            {"field": field, "unit": {unit: str(power) for unit, power in info.unit.items()}}
            for field, info in self.field_units.items()
        ]
        template_vars = dict(constants=consts, symbols=symbols, semantics=semantics,
                             implementation=implementation, field_units=field_units)
        user_prompt = user_prompt_template.render(**template_vars)
        return user_prompt

    def get_field_unit(self, field_name: str) -> Optional[Quantity]:
        """
        Get unit information based on field name and convert to pint Quantity object

        Args:
            field_name: Field name (e.g., 'speed')

        Returns:
            If corresponding field information is found, return pint Quantity object, otherwise return None
        """
        if field_name in self.field_units:
            field_info = self.field_units[field_name]
            return self._convert_to_pint_quantity(field_info.unit)
        return None

    def get_constant_unit(self, start_pos: int, value: float | int) -> Optional[Quantity]:
        """
        Get unit information based on start_pos and convert to pint Quantity object

        Use start_pos to uniquely identify each constant, supporting multiple constants with same value but different units

        Args:
            start_pos: The start position of the constant in the source code (from node.meta.start_pos)
            value: Constant value (for defensive checking)

        Returns:
            If corresponding constant information is found, return pint Quantity object, otherwise return None
        """
        # Look up constant by start_pos
        if start_pos in self.constant_units_map:
            const = self.constant_units_map[start_pos]

            # Defensive check to ensure value matches
            if const.value != value:
                return None

            return self._convert_to_pint_quantity(const.unit, value)

        # If constant not found in map, return None
        return None

    def get_symbol_unit(self, name: str) -> Optional[Quantity]:
        """
        Get unit information based on symbol name and convert to pint Quantity object

        Args:
            name: Symbol name (e.g., 'NTHRESHOLD1')

        Returns:
            If corresponding symbol information is found, return pint Quantity object, otherwise return None
        """
        for symbol in self.symbol_units:
            if symbol.name == name:
                return self._convert_to_pint_quantity(symbol.unit)
        return None

    def _convert_to_pint_quantity(self, unit: Unit | LLMUnit, value: float | int = 1.0) -> Quantity:
        """
        Convert internal Unit dictionary format to pint Quantity object

        Hybrid approach:
        - Integer powers: handled programmatically (efficient)
        - Fractional powers: handled via string parsing (precise)

        Args:
            unit: Internal unit dict or LLM unit list, e.g., {'m': Fraction(1, 1)} or [{'name': 'm', 'power': '1'}]
            value: Magnitude value for the quantity

        Returns:
            Corresponding pint Quantity object
        """

        # If unit is empty, return dimensionless quantity with unit
        if not unit:
            return self.Q_(value, '')

        # Initialize accumulator with the value
        result_quantity = self.Q_(value)

        # Separate integer and fractional powers
        frac_power_units_str = []

        unit_items = unit.items() if isinstance(unit, dict) else (
            (unit_power.name, unit_power.power) for unit_power in unit
        )

        for unit_symbol, power_value in unit_items:
            power = Fraction(power_value)
            # Integer power: handle programmatically
            if power.denominator == 1:
                result_quantity *= self.ureg(unit_symbol) ** power.numerator
            # Fractional power: build string fragment
            else:
                frac_power_units_str.append(f"{unit_symbol}**({power.numerator}/{power.denominator})")

        # If fractional powers exist, parse string and multiply
        if frac_power_units_str:
            frac_part_quantity = self.ureg("*".join(frac_power_units_str))
            result_quantity *= frac_part_quantity

        return result_quantity



class UnitAnalyzer:
    """
    Analyze unit compatibility in expressions using the pint library for unit checking.
    """

    def __init__(self, input_dir: Path, custom_prompt_template: str):
        self.manager = UnitManager(input_dir, custom_prompt_template=custom_prompt_template)
        self.bfunc_id = None

    def analyze(
        self,
        agno_agent: Agent,
        bfunc_id: str,
        tree: Tree,
        semantics: str,
        implementation: str,
    ) -> tuple[bool, str | None]:
        """
        Analyze unit compatibility in expressions

        Args:
            agno_agent: Agent for querying unit information
            bfunc_id: Function ID
            tree: Parse tree
            semantics: Function semantics
            implementation: Function implementation

        Returns:
            (True, None): Analysis passed, no errors
            (False, error_message): Analysis failed, return error message
        """

        self.bfunc_id = bfunc_id

        # Initial query for constant and symbol units
        query_success = self.manager.query_constant_and_symbol_units(
            agno_agent,
            tree,
            semantics,
            implementation,
        )
        if not query_success:
            return True, None  # If query fails, conservatively return success


        # Analyze all num_cmp_expr nodes in the tree
        errors = []
        for node in tree.iter_subtrees():
            if node.data in ['prod_num_cmp_expr_1', 'prod_num_cmp_expr_2']:
                success, result = self._analyze_num_cmp_expr(node)
                if not success and isinstance(result, str):
                    errors.append(result)

        if errors:
            return False, "\n".join(errors)
        else:
            return True, None

    def _check_angle_unit_mismatch(self, left_result: Quantity, right_result: Quantity) -> bool:
        """
        Check if there's a mismatch between angle units

        Two angle units match only if:
        - Same base unit (degree or radian or steradian)
        - Same power/exponent

        Examples:
        - radian vs degree → mismatch (different base)
        - radian**2 vs degree**2 → mismatch (different base)
        - radian vs radian**2 → mismatch (different power)
        - steradian vs degree**2 → mismatch (steradian ≠ radian**2 in pint)

        Args:
            left_result: Left operand quantity
            right_result: Right operand quantity

        Returns:
            True if incompatible angle units are mixed, False otherwise
        """
        def _get_angle_signature(quantity: Quantity) -> tuple[str, int] | None:
            """
            Get the angle unit signature (base_unit, power)

            Normalizes angle units to base unit + power:
            - steradian → ('radian', 2) since steradian = radian²
            - square_degree → ('degree', 2) since square_degree = degree²
            - radian**n → ('radian', n)
            - degree**n → ('degree', n)

            Returns:
                ('degree', power): for degree-based units
                ('radian', power): for radian-based units
                None: not an angle unit
            """
            try:
                # Access pint's internal units container
                unit_dict = getattr(quantity.units, '_units', None)
                if unit_dict is None:
                    unit_dict = getattr(quantity.units, '_inner', None)

                if unit_dict is None:
                    return None

                # Only check pure angle units (no compound units like deg/m)
                if len(unit_dict) != 1:
                    return None

                # Normalize angle units to base unit + power

                # steradian is radian²
                if 'steradian' in unit_dict:
                    power = unit_dict['steradian']
                    # steradian with power n means radian^(2n)
                    return ('radian', 2 * power)

                # square_degree is degree²
                if 'square_degree' in unit_dict:
                    power = unit_dict['square_degree']
                    # square_degree with power n means degree^(2n)
                    return ('degree', 2 * power)

                # degree with any power
                if 'degree' in unit_dict:
                    return ('degree', unit_dict['degree'])

                # radian with any power
                if 'radian' in unit_dict:
                    return ('radian', unit_dict['radian'])

                return None

            except Exception:
                return None

        # Get angle signatures for both quantities
        left_sig = _get_angle_signature(left_result)
        right_sig = _get_angle_signature(right_result)

        # If either is not a pure angle unit, no mismatch
        if left_sig is None or right_sig is None:
            return False

        # Mismatch if signatures are different
        # (different base unit OR different power)
        return left_sig != right_sig

    def _analyze_expr(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze expression node and return result

        Return values:
            - (True, quantity): Successfully analyzed unit
            - (True, None): Unable to analyze, but not an error
            - (False, error_message): Analysis error, return error message
        """
        if node.data == 'prod_num_term_single':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_add':
            return self._analyze_num_add(node)
        elif node.data == 'prod_num_sub':
            return self._analyze_num_sub(node)
        elif node.data == 'prod_num_factor_single':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_mul':
            return self._analyze_num_mul(node)
        elif node.data == 'prod_num_div':
            return self._analyze_num_div(node)
        elif node.data == 'prod_num_mod':
            return self._analyze_num_mod(node)
        elif node.data == 'prod_num_factor_neg':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_factor_paren':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_factor_math_func':
            return self._analyze_math_func(node.children[0])
        elif node.data == 'prod_num_factor_field':
            # handle prod_num_field inside
            return self._analyze_field(node)
        elif node.data == 'prod_num_factor_literal':
            return self._analyze_constant(node.children[0])

        elif node.data == 'prod_num_target_add':
            return self._analyze_num_target_add(node)
        elif node.data == 'prod_num_target_sub':
            return self._analyze_num_target_sub(node)
        elif node.data == 'prod_num_target_term':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_target_mul':
            return self._analyze_num_target_mul(node)
        elif node.data == 'prod_num_target_div':
            return self._analyze_num_target_div(node)
        elif node.data == 'prod_num_target_mod':
            return self._analyze_num_target_mod(node)
        elif node.data == 'prod_num_target_factor':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_target_threshold':
            return self._analyze_symbol(node)
        elif node.data == 'prod_num_target_num_expr':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_target_paren':
            return self._analyze_expr(node.children[0])
        elif node.data == 'prod_num_target_neg':
            return self._analyze_expr(node.children[0])

        return True, None

    # num_cmp_expr: num_expr NUM_CMP_OP num_target_expr -> prod_num_cmp_expr_2
    # num_cmp_expr: num_target_expr NUM_CMP_OP num_expr -> prod_num_cmp_expr_1
    def _analyze_num_cmp_expr(self, node: Tree) -> tuple[bool, str | None]:
        """
        Analyze numerical comparison expressions

        Return values:
            - (True, None): Comparison expression is correct, or cannot be determined
            - (False, error_message): Comparison expression has errors
        """
        left_expr = node.children[0]
        cmp_op = node.children[1]
        right_expr = node.children[2]

        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(left_expr)
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(right_expr)
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        # Check unit compatibility
        try:
            # is_compatible_with requires dimensionality is the same (as left and right are both Quantity)
            if not left_result.is_compatible_with(right_result):
                # 1. Both have dimensions --> Error
                # 2. One has dimensions, other is dimensionless but has units --> Error
                if (left_result.dimensionality and right_result.dimensionality) \
                    or (not left_result.dimensionality and left_result.units != '') \
                    or (not right_result.dimensionality and right_result.units != ''):

                    error = ImplSemanticError(
                        f"Unit compatibility error in comparison: " \
                        f"({left_result.dimensionality}, {left_result.units}) and " \
                        f"({right_result.dimensionality}, {right_result.units}) are not compatible",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        f"{left_expr.pretty()} {cmp_op.value} {right_expr.pretty()}"
                    )
                    return False, str(error)

            # Ad-hoc check: detect degree and radian mismatch
            if self._check_angle_unit_mismatch(left_result, right_result):
                error = ImplSemanticError(
                    f"Angle unit mismatch in comparison: " \
                    f"mixing degree and radian ({left_result.units} vs {right_result.units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    f"{left_expr.pretty()} {cmp_op.value} {right_expr.pretty()}"
                )
                return False, str(error)

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit check error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                f"{left_expr.pretty()} {cmp_op.value} {right_expr.pretty()}"
            )
            return False, str(error)

        return True, None

    # num_expr: num_term "+" num_expr -> prod_num_add
    def _analyze_num_add(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze addition expressions

        Detection rules:
            - If two quantities are compatible (strictly same dimensions), then detection passes.
                - Special ad-hoc check: reject degree + radian mixing
                - Dimensionless quantities in SI can all be converted to each other.
            - If two quantities are not compatible
                - If any quantity is dimensionless and unitless, then detection passes.
                - If any quantity is dimensionless but has units, then detection fails.
                - If both quantities have dimensions, then detection fails.

        Return values:
            - (True, quantity): Successfully analyzed unit
            - (True, None): Unable to analyze, but not an error
            - (False, error_message): Analysis error, return error message
        """
        # Get left operand
        success, left_result = self._analyze_expr(node.children[0])
        if not success:
            return success, left_result
        if left_result is None:
            return True, None

        # Get right operand
        success, right_result = self._analyze_expr(node.children[1])
        if not success:
            return success, right_result
        if right_result is None:
            return True, None

        try:
            # Check compatibility
            if not left_result.is_compatible_with(right_result):
                if (left_result.dimensionality and right_result.dimensionality) \
                    or (not left_result.dimensionality and left_result.units != '') \
                    or (not right_result.dimensionality and right_result.units != ''):

                    error = ImplSemanticError(
                        f"Addition unit compatibility error: " \
                        f"({left_result.dimensionality}, {left_result.units}) and " \
                        f"({right_result.dimensionality}, {right_result.units}) are not compatible",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

            # Ad-hoc check: detect degree and radian mismatch
            if self._check_angle_unit_mismatch(left_result, right_result):
                error = ImplSemanticError(
                    f"Angle unit mismatch in addition: " \
                    f"mixing degree and radian ({left_result.units} vs {right_result.units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit check error in addition: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

        return True, left_result

    # num_expr: num_term "-" num_expr -> prod_num_sub
    def _analyze_num_sub(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze subtraction expressions

        Detection rules are same as addition with ad-hoc degree/radian check
        """
        # Get left operand
        success, left_result = self._analyze_expr(node.children[0])
        if not success:
            return success, left_result
        if left_result is None:
            return True, None

        # Get right operand
        success, right_result = self._analyze_expr(node.children[1])
        if not success:
            return success, right_result
        if right_result is None:
            return True, None

        try:
            # Check compatibility
            if not left_result.is_compatible_with(right_result):
                if (left_result.dimensionality and right_result.dimensionality) \
                    or (not left_result.dimensionality and left_result.units != '') \
                    or (not right_result.dimensionality and right_result.units != ''):

                    error = ImplSemanticError(
                        f"Subtraction unit compatibility error: " \
                        f"({left_result.dimensionality}, {left_result.units}) and " \
                        f"({right_result.dimensionality}, {right_result.units}) are not compatible",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

            # Ad-hoc check: detect degree and radian mismatch
            if self._check_angle_unit_mismatch(left_result, right_result):
                error = ImplSemanticError(
                    f"Angle unit mismatch in subtraction: " \
                    f"mixing degree and radian ({left_result.units} vs {right_result.units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit check error in subtraction: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

        return True, left_result

    # num_term: num_factor "\u00d7" num_term -> prod_num_mul
    def _analyze_num_mul(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze multiplication expressions

        Detection rules: Units of two quantities are multiplied, no need to consider compatibility
        """
        # Get left operand
        success, left_result = self._analyze_expr(node.children[0])
        if not success:
            return success, left_result
        if left_result is None:
            return True, None

        success, right_result = self._analyze_expr(node.children[1])
        if not success:
            return success, right_result
        if right_result is None:
            return True, None

        try:
            # Multiplication: units multiply
            result = left_result * right_result

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit calculation error in multiplication: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

        return True, result

    # num_term: num_factor "\u00f7" num_term -> prod_num_div
    def _analyze_num_div(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze division expressions

        Detection rules: Units of two quantities are divided, no need to consider compatibility
        """
        # Get left operand
        success, left_result = self._analyze_expr(node.children[0])
        if not success:
            return success, left_result
        if left_result is None:
            return True, None

        success, right_result = self._analyze_expr(node.children[1])
        if not success:
            return success, right_result
        if right_result is None:
            return True, None

        try:
            # Division: units divide
            result = left_result / right_result

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit calculation error in division: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

        return True, result

    # num_term: num_factor "%" num_term -> prod_num_mod
    def _analyze_num_mod(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze modulo expressions

        Detection rules:
            - A unitless right operand is permitted.
            - Otherwise, both operands must use exactly the same unit.
        """
        # Get left operand
        success, left_result = self._analyze_expr(node.children[0])
        if not success:
            return success, left_result
        if left_result is None:
            return True, None

        success, right_result = self._analyze_expr(node.children[1])
        if not success:
            return success, right_result
        if right_result is None:
            return True, None

        try:
            right_is_unitless = not right_result.dimensionality and right_result.units == ''
            if not right_is_unitless and left_result.units != right_result.units:
                error = ImplSemanticError(
                    "Modulo operation error: Right operand must be unitless or use "
                    f"the same unit as the left operand ({left_result.units}), but got "
                    f"({right_result.dimensionality}, {right_result.units})",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Unit check error in modulo operation: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

        # Modulo operation result keeps the unit of left operand
        return True, left_result

    # num_factor: math_func_expr -> prod_num_factor_math_func
    # math_func_expr: "abs" "(" num_expr ")" | "sin" "(" num_expr ")" | ...
    def _analyze_math_func(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze mathematical functions
        """
        # Get function name
        func_type = node.data
        func_name = func_type[len('prod_math_func_'):]

        # Get parameters
        params = []
        if func_name == 'pow':
            success, result = self._analyze_expr(node.children[0])
            if not success:
                return success, result
            if result is None:
                return True, None
            params.append(result)

            success, result = self._analyze_constant(node.children[1])
            if not success:
                return success, result
            if result is None:
                return True, None
            params.append(result)
        else:
            for child in node.children:
                success, result = self._analyze_expr(child)
                if not success:
                    return success, result
                if result is None:
                    return True, None
                params.append(result)

        def analyze_trig_func(func_name: str, params: list[Quantity]) -> tuple[bool, str | None | Quantity]:

            if func_name in ['sin', 'cos', 'tan']:
                # Require parameter in radian units
                if params[0].units != self.manager.ureg.radian:
                    error = ImplSemanticError(
                        f"Function {func_name} strictly requires radian unit, "\
                        f"but got ({params[0].dimensionality}, {params[0].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)
                # Return unitless
                return True, self.manager.Q_(1.0, '')

            elif func_name in ['asin', 'acos', 'atan']:
                # Require parameter dimensionless and unitless
                if params[0].units != self.manager.ureg.dimensionless:
                    error = ImplSemanticError(
                        f"Function {func_name} requires dimensionless parameter without unit, "\
                        f"but got ({params[0].dimensionality}, {params[0].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)
                # Return radian units
                return True, self.manager.Q_(1.0, 'radian')

            # Special handling for atan2
            elif func_name == 'atan2':

                # Two parameters must have compatible units
                if not params[0].is_compatible_with(params[1]):
                    error = ImplSemanticError(
                        f"Function {func_name} requires compatible units for parameters: " \
                        f"({params[0].dimensionality}, {params[0].units}) vs " \
                        f"({params[1].dimensionality}, {params[1].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

                # Ad-hoc check: detect angle unit mismatch
                if self._check_angle_unit_mismatch(params[0], params[1]):
                    error = ImplSemanticError(
                        f"Angle unit mismatch in {func_name}: " \
                        f"mixing degree and radian ({params[0].units} vs {params[1].units}). " \
                        f"Consider explicit unit conversion.",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

                # Return radian units
                return True, self.manager.Q_(1.0, 'radian')

        def analyze_angle_conversion_func(func_name: str, params: list[Quantity]) -> tuple[bool, str | None | Quantity]:

            if func_name == 'degrees':
                # Check if parameter is in radians
                if params[0].units != self.manager.ureg.radian:
                    error = ImplSemanticError(
                        f"Function {func_name} requires radian unit input, "\
                        f"but got ({params[0].dimensionality}, {params[0].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)
                # Return degree units
                return True, self.manager.Q_(1.0, 'degree')

            elif func_name == 'radians':
                # Check if parameter is in degrees
                if params[0].units != self.manager.ureg.degree:
                    error = ImplSemanticError(
                        f"Function {func_name} requires degree unit input, "\
                        f"but got ({params[0].dimensionality}, {params[0].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)
                # Return radian units
                return True, self.manager.Q_(1.0, 'radian')

        def analyze_power_func(func_name: str, params: list[Quantity]) -> tuple[bool, str | None | Quantity]:

            if func_name == 'pow':

                # Exponent must be dimensionless and unitless
                if params[1].dimensionality or params[1].units != '':
                    error = ImplSemanticError(
                        f"Function {func_name} requires dimensionless and unitless exponent, "\
                        f"but got ({params[1].dimensionality}, {params[1].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

                # Use pint's ** operator to calculate units
                exponent = float(params[1].magnitude)
                return True, params[0] ** exponent

            elif func_name == 'sqrt':
                # Square root
                return True, params[0] ** 0.5

            elif func_name == 'cbrt':
                # Cube root
                return True, params[0] ** (1/3)

        def analyze_exp_log_func(func_name: str, params: list[Quantity]) -> tuple[bool, str | None | Quantity]:

            # Require parameter to be dimensionless and unitless
            if params[0].dimensionality or params[0].units != '':
                error = ImplSemanticError(
                    f"Function {func_name} requires dimensionless and unitless parameter, but got {params[0].units}",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)
            # Return dimensionless
            return True, self.manager.Q_(1.0, '')

        def analyze_minmax_func(func_name: str, params: list[Quantity]) -> tuple[bool, str | None | Quantity]:

            # Compatibility check, use same logic as addition and subtraction
            if not params[0].is_compatible_with(params[1]):
                if (params[0].dimensionality and params[1].dimensionality) \
                    or (not params[0].dimensionality and params[0].units != '') \
                    or (not params[1].dimensionality and params[1].units != ''):

                    error = ImplSemanticError(
                        f"Function {func_name} requires compatible units for parameters: " \
                        f"({params[0].dimensionality}, {params[0].units}) vs " \
                        f"({params[1].dimensionality}, {params[1].units})",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

            # Ad-hoc check: detect angle unit mismatch
            if self._check_angle_unit_mismatch(params[0], params[1]):
                error = ImplSemanticError(
                    f"Angle unit mismatch in {func_name}: " \
                    f"mixing degree and radian ({params[0].units} vs {params[1].units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

            # Return the unit of the side that has units
            if params[0].dimensionality:
                return True, params[0]
            else:
                return True, params[1]

        def analyze_abs_func(params: list[Quantity]) -> tuple[bool, str | None | Quantity]:
            return True, params[0]


        try:
            # Process by function type classification
            if func_name in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan', 'atan2']:
                return analyze_trig_func(func_name, params)
            elif func_name in ['degrees', 'radians']:
                return analyze_angle_conversion_func(func_name, params)
            elif func_name in ['pow', 'sqrt', 'cbrt']:
                return analyze_power_func(func_name, params)
            elif func_name in ['exp', 'log', 'log10', 'log1p']:
                return analyze_exp_log_func(func_name, params)
            elif func_name in ['min', 'max']:
                return analyze_minmax_func(func_name, params)
            elif func_name == 'abs':
                return analyze_abs_func(params)

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Math function unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

    # num_factor: num_field -> prod_num_factor_field
    # num_target_expr: num_field -> prod_num_target_field
    def _analyze_field(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze fields
        """
        # Get prod_num_field node
        node = node.children[0]

        # CUSTOM_NUM_FIELD_NAME
        field_name = node.children[1].value

        # Use UnitManager to get field units
        quantity = self.manager.get_field_unit(field_name)
        if quantity:
            return True, quantity

        # If field unit information cannot be found, handle conservatively as None
        return True, None

    # SIGNED_NUMBER (prod_num_factor_literal, prod_math_func_pow)
    def _analyze_constant(self, const_token: Token) -> tuple[bool, str | None | Quantity]:
        """
        Analyze constants

        Args:
            const_token: SIGNED_NUMBER token (Lark Token type, not Tree)
        """
        # Parse value from token
        value = parse_numeric_literal(const_token.value)

        # Use const_token.start_pos to uniquely identify this constant
        start_pos = const_token.start_pos

        # Use UnitManager to get constant units by start_pos
        quantity = self.manager.get_constant_unit(start_pos, value)
        if quantity:
            return True, quantity

        # If constant unit information cannot be found, return None
        return True, None

    # num_target_factor: NUM_SYMBOL NATURAL -> prod_num_target_threshold
    def _analyze_symbol(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze symbols (e.g., NTHRESHOLD1)
        """
        symbol_name = f"{node.children[0].value}{node.children[1].value}"

        # Use UnitManager to get symbol units
        quantity = self.manager.get_symbol_unit(symbol_name)
        if quantity:
            return True, quantity

        # If symbol unit information cannot be found, handle conservatively as None
        return True, None

    # num_target_expr: num_target_term "+" num_target_expr -> prod_num_target_add
    def _analyze_num_target_add(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze addition operations in target expressions

        Detection rules with ad-hoc degree/radian check:
            - Check dimensional compatibility
            - Special check: reject degree + radian mixing
        """
        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(node.children[0])
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(node.children[1])
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        left_quantity = left_result
        right_quantity = right_result

        try:
            # Check dimensional compatibility
            if not left_quantity.is_compatible_with(right_quantity):
                if (left_quantity.dimensionality and right_quantity.dimensionality) \
                    or (not left_quantity.dimensionality and left_quantity.units != '') \
                    or (not right_quantity.dimensionality and right_quantity.units != ''):

                    error = ImplSemanticError(
                        f"Addition unit compatibility error in target expression: " \
                        f"({left_result.dimensionality}, {left_result.units}) and " \
                        f"({right_result.dimensionality}, {right_result.units}) are not compatible",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

            # Ad-hoc check: detect degree and radian mismatch
            if self._check_angle_unit_mismatch(left_quantity, right_quantity):
                error = ImplSemanticError(
                    f"Angle unit mismatch in target expression addition: " \
                    f"mixing degree and radian ({left_result.units} vs {right_result.units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

            # Addition result uses the unit of the side with dimensions
            if left_quantity.dimensionality:
                return True, left_quantity
            else:
                return True, right_quantity

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Target addition unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

    # num_target_expr: num_target_term "-" num_target_expr -> prod_num_target_sub
    def _analyze_num_target_sub(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze subtraction operations in target expressions

        Detection rules with ad-hoc degree/radian check:
            - Check dimensional compatibility
            - Special check: reject degree - radian mixing
        """
        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(node.children[0])
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(node.children[1])
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        left_quantity = left_result
        right_quantity = right_result

        try:
            # Check dimensional compatibility
            if not left_quantity.is_compatible_with(right_quantity):
                if (left_quantity.dimensionality and right_quantity.dimensionality) \
                    or (not left_quantity.dimensionality and left_quantity.units != '') \
                    or (not right_quantity.dimensionality and right_quantity.units != ''):

                    error = ImplSemanticError(
                        f"Subtraction unit compatibility error in target expression: " \
                        f"({left_quantity.dimensionality}, {left_quantity.units}) and " \
                        f"({right_quantity.dimensionality}, {right_quantity.units}) are not compatible",
                        self.bfunc_id,
                        node.meta.line,
                        node.meta.column,
                        node.pretty()
                    )
                    return False, str(error)

            # Ad-hoc check: detect degree and radian mismatch
            if self._check_angle_unit_mismatch(left_quantity, right_quantity):
                error = ImplSemanticError(
                    f"Angle unit mismatch in target expression subtraction: " \
                    f"mixing degree and radian ({left_result.units} vs {right_result.units}). " \
                    f"Consider explicit unit conversion.",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

            # Subtraction result uses the unit of the side with dimensions
            if left_quantity.dimensionality:
                return True, left_quantity
            else:
                return True, right_quantity

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Target subtraction unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

    # num_target_term: num_target_factor "\u00d7" num_target_term -> prod_num_target_mul
    def _analyze_num_target_mul(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze multiplication operations in target expressions

        Detection rules: Units multiply directly, no need to consider compatibility
        """
        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(node.children[0])
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(node.children[1])
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        left_quantity = left_result
        right_quantity = right_result

        try:
            # Multiplication: units multiply
            return True, left_quantity * right_quantity

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Target multiplication unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

    # num_target_term: num_target_factor "\u00f7" num_target_term -> prod_num_target_div
    def _analyze_num_target_div(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze division operations in target expressions

        Detection rules: Units divide directly, no need to consider compatibility
        """
        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(node.children[0])
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(node.children[1])
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        left_quantity = left_result
        right_quantity = right_result

        try:
            # Division: units divide
            return True, left_quantity / right_quantity

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Target division unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

    # num_target_term: num_target_factor "%" num_target_term -> prod_num_target_mod
    def _analyze_num_target_mod(self, node: Tree) -> tuple[bool, str | None | Quantity]:
        """
        Analyze modulo operations in target expressions

        Detection rules:
            - A unitless right operand is permitted.
            - Otherwise, both operands must use exactly the same unit.
        """
        # Analyze left and right operands
        success_left, left_result = self._analyze_expr(node.children[0])
        if not success_left:
            return False, left_result

        success_right, right_result = self._analyze_expr(node.children[1])
        if not success_right:
            return False, right_result

        # If units cannot be analyzed, handle conservatively
        if left_result is None or right_result is None:
            return True, None

        left_quantity = left_result
        right_quantity = right_result

        try:
            right_is_unitless = not right_quantity.dimensionality and right_quantity.units == ''
            if not right_is_unitless and left_quantity.units != right_quantity.units:
                error = ImplSemanticError(
                    "Modulo operation error in target expression: Right operand must be "
                    f"unitless or use the same unit as the left operand ({left_quantity.units}), "
                    f"but got ({right_quantity.dimensionality}, {right_quantity.units})",
                    self.bfunc_id,
                    node.meta.line,
                    node.meta.column,
                    node.pretty()
                )
                return False, str(error)

            # Result keeps the unit of left operand
            return True, left_quantity

        except Exception as e:
            # Handle other possible errors
            error = ImplSemanticError(
                f"Target modulo unit calculation error: {str(e)}",
                self.bfunc_id,
                node.meta.line,
                node.meta.column,
                node.pretty()
            )
            return False, str(error)

class ConstraintSemanticValidator:
    def __init__(self, input_dir: Path, agent: Agent):
        self.agent = agent
        self.parser = Lark(STRUCTURE_GRAMMAR, parser="earley", propagate_positions=True, ambiguity="resolve")
        context_definitions_path = input_dir / "context_schema.toml"
        if not context_definitions_path.exists():
            raise FileNotFoundError(f"Missing context_schema.toml: {context_definitions_path}")

        with open(context_definitions_path, "rb") as f:
            fields = tomllib.load(f)["context_definitions"]["fields"]

        str_field_names: list[str] = []
        num_field_names: list[str] = []
        for field_name, field_info in fields.items():
            if field_info["type"] in ["int", "float"]:
                num_field_names.append(field_name)
            else:
                str_field_names.append(field_name)

        str_field_name_regex = "|".join(re.escape(name) for name in sorted(str_field_names, key=len, reverse=True))
        num_field_name_regex = "|".join(re.escape(name) for name in sorted(num_field_names, key=len, reverse=True))

        body_grammar = BODY_GRAMMAR.format(
            str_field_name_regex=str_field_name_regex,
            num_field_name_regex=num_field_name_regex,
        )
        self.body_parser = Lark(body_grammar, parser="earley", propagate_positions=True)

        validation_prompt = """
You are validating the unit consistency of expressions in data constraints.

The dataset has the following field units:
<field_units>
{% for field_info in field_units %}
- {{ field_info.field }}: {{ field_info.unit }}
{% endfor %}
</field_units>

IMPORTANT: The unit format follows pint package convention with their corresponding powers:
- {} means unitless/dimensionless fields
- {"s": "1"} means seconds
- {"km": "1", "h": "-1"} means kilometers per hour (km/h)
- {"degree": "1"} means degrees
When you return units, use the SAME format.

Now, analyze the units of the given constants and symbols in the expression below.

<constants>
{{ constants }}
</constants>

<symbols>
{{ symbols }}
</symbols>

<expression>
semantics: {{ semantics }}
implementation: {{ implementation }}
</expression>

IMPORTANT NOTES:
1. For field references (e.g., v1.timestamp, v2.speed), use the field units provided above.
2. For constants, infer their units based on the context and mathematical operations.
3. For symbols (e.g., NTHRESHOLD1), infer their units based on how they are used in comparisons.
4. The constants and symbols are both collected from left to right in the given expression.
5. The name of unit should be acceptable by pint package (e.g., 'second', 'meter', 'kilometer', 'hour').
6. The order of constants and symbols in your response must strictly follow the order provided above.
"""
        self.unit_analyzer = UnitAnalyzer(input_dir, custom_prompt_template=validation_prompt)

    def check_structure_syntax(self, structure: str) -> tuple[bool, str, Tree | None]:
        class StructureTransformer(Transformer):
            def structure(self, items):
                return items[0]

            def prod_structure_expr(self, items):
                return items[0]

            def prod_or_expr(self, items):
                return items[0]

            def prod_and_expr(self, items):
                return items[0]

            def prod_not_expr(self, items):
                return items[0]

            def prod_atom_expr(self, items):
                return items[0]

            def prod_paren(self, items):
                return items[0]

            def prod_bfunc(self, items):
                return items[0]

        try:
            tree = self.parser.parse(structure)
            tree = StructureTransformer().transform(tree)
            return True, "", tree
        except UnexpectedToken as e:
            expected = ", ".join(e.expected)
            token_info = f"'{e.token}'"
            if hasattr(e.token, "type"):
                token_info += f" (type: {e.token.type})"
            if hasattr(e.token, "value"):
                token_info += f" (value: '{e.token.value}')"
            error = SasSyntaxError(
                f"Expected: {expected}\nFound: {token_info}",
                e.line,
                e.column,
                e.get_context(structure, span=len(structure)),
            )
            return False, str(error), None
        except UnexpectedCharacters as e:
            error = SasSyntaxError(
                f"Unexpected character: '{e.char}'",
                e.line,
                e.column,
                e.get_context(structure, span=len(structure)),
            )
            return False, str(error), None
        except Exception as exc:
            error = SasSyntaxError(f"Error occurred during parsing: {exc}", 1, 1, structure)
            return False, str(error), None

    def extract_variable_name(self, node: Tree) -> str:
        assert node.data == "prod_variable"
        assert len(node.children) == 1 and isinstance(node.children[0], Token)
        return f"v{node.children[0].value}"

    def get_id_param_map_from_tree(self, tree: Tree) -> dict[str, list[str]]:
        id_param_map: dict[str, list[str]] = {}

        def _traverse(node: Tree) -> None:
            if node.data == "prod_bfunc_signature":
                bfunc_id = f"bfunc{node.children[0].value}"
                params = [self.extract_variable_name(var_node) for var_node in node.children[1].children]
                id_param_map[bfunc_id] = params
            elif node.data in ["prod_forall", "prod_exists"]:
                _traverse(node.children[1])
            elif node.data in ["prod_and", "prod_or", "prod_implies"]:
                _traverse(node.children[0])
                _traverse(node.children[1])
            elif node.data == "prod_not":
                _traverse(node.children[0])

        _traverse(tree)
        return id_param_map

    def check_param_validity_in_tree(self, tree: Tree) -> tuple[bool, str]:
        def _traverse(node: Tree, current_scope: set[str]) -> tuple[bool, str]:
            if node.data == "prod_bfunc_signature":
                bfunc_id = f"bfunc{node.children[0].value}"
                used_vars = {self.extract_variable_name(var_node) for var_node in node.children[1].children}
                invalid_vars = used_vars - current_scope
                if invalid_vars:
                    return False, (
                        f"bfunc {bfunc_id} uses variables {sorted(invalid_vars)} "
                        "that are not defined outside of the bfunc"
                    )
                return True, ""

            if node.data in ["prod_forall", "prod_exists"]:
                new_scope = current_scope.copy()
                new_scope.add(self.extract_variable_name(node.children[0]))
                return _traverse(node.children[1], new_scope)

            if node.data in ["prod_and", "prod_or", "prod_implies"]:
                left_ok, left_msg = _traverse(node.children[0], current_scope)
                if not left_ok:
                    return False, left_msg
                return _traverse(node.children[1], current_scope)

            if node.data == "prod_not":
                return _traverse(node.children[0], current_scope)

            raise ValueError(f"Unexpected node type: {node.data}")

        return _traverse(tree, set())

    def check_signature_consistency(self, tree: Tree, bfuncs: list[dict[str, Any]]) -> tuple[bool, str]:
        id_params_from_tree = self.get_id_param_map_from_tree(tree)
        id_params_from_signatures = {bfunc["id"]: bfunc["parameters"] for bfunc in bfuncs}

        used_ids = set(id_params_from_tree.keys())
        defined_ids = set(id_params_from_signatures.keys())
        if used_ids != defined_ids:
            missing = used_ids - defined_ids
            extra = defined_ids - used_ids
            message = "Bfunc ID mismatch between structure and signatures.\n"
            if missing:
                message += f"Used in structure but not defined: {sorted(missing)}\n"
            if extra:
                message += f"Defined but not used in structure: {sorted(extra)}"
            return False, message.strip()

        for bfunc_id in used_ids:
            params_in_tree = id_params_from_tree[bfunc_id]
            params_in_signature = id_params_from_signatures[bfunc_id]
            if len(params_in_tree) != len(params_in_signature):
                return False, (
                    f"Parameter count mismatch for {bfunc_id}.\n"
                    f"In structure: {len(params_in_tree)} parameters {params_in_tree}\n"
                    f"In signature: {len(params_in_signature)} parameters {params_in_signature}"
                )

        return True, ""

    def check_implementation_consistency(self, bfuncs: list[dict[str, Any]]) -> tuple[bool, str]:
        param_pattern = r"v\d+\."
        for bfunc in bfuncs:
            declared_params = set(bfunc["parameters"])
            found_params = {param[:-1] for param in re.findall(param_pattern, bfunc["implementation"])}
            if not found_params.issubset(declared_params):
                return False, (
                    f"Parameters mismatch for {bfunc['id']}.\n"
                    f"Used but not declared parameters: {sorted(found_params - declared_params)}"
                )
        return True, ""

    def check_unit_compatibility(self, constraint_data: dict[str, Any]) -> tuple[bool, str]:

        for bfunc in constraint_data["bfuncs"]:
            try:
                tree = self.body_parser.parse(bfunc["implementation"])
                success, error = self.unit_analyzer.analyze(
                    self.agent,
                    bfunc["id"],
                    tree,
                    bfunc["semantics"],
                    bfunc["implementation"],
                )
                if not success:
                    return False, f"Unit check failed for {bfunc['id']}: {error}"
            except DeepSeekRequestError:
                raise
            except Exception as exc:
                return False, f"Unit analysis error for {bfunc['id']}: {exc}"

        return True, ""

    def validate_constraint(self, constraint_data: dict[str, Any]) -> dict[str, Any]:
        result: dict[str, Any] = {
            "structure": constraint_data["structure"],
            "semantics": constraint_data["semantics"],
            "checks": {
                "1.1_param_scope": {"passed": False, "error": ""},
                "1.2_signature_consistency": {"passed": False, "error": ""},
                "2.1_impl_consistency": {"passed": False, "error": ""},
            },
            "overall_passed": False,
        }
        result["checks"]["2.2_unit_compatibility"] = {"passed": False, "error": ""}

        _, _, tree = self.check_structure_syntax(constraint_data["structure"])
        if tree is None:
            result["error"] = (
                "Unexpected: Failed to parse structure "
                "(this should not happen for invention-generated constraints)"
            )
            return result

        scope_success, scope_error = self.check_param_validity_in_tree(tree)
        result["checks"]["1.1_param_scope"]["passed"] = scope_success
        if not scope_success:
            result["checks"]["1.1_param_scope"]["error"] = scope_error
            return result

        sig_success, sig_error = self.check_signature_consistency(tree, constraint_data["bfuncs"])
        result["checks"]["1.2_signature_consistency"]["passed"] = sig_success
        if not sig_success:
            result["checks"]["1.2_signature_consistency"]["error"] = sig_error
            return result

        impl_success, impl_error = self.check_implementation_consistency(constraint_data["bfuncs"])
        result["checks"]["2.1_impl_consistency"]["passed"] = impl_success
        if not impl_success:
            result["checks"]["2.1_impl_consistency"]["error"] = impl_error
            return result

        unit_success, unit_error = self.check_unit_compatibility(constraint_data)
        result["checks"]["2.2_unit_compatibility"]["passed"] = unit_success
        if not unit_success:
            result["checks"]["2.2_unit_compatibility"]["error"] = unit_error
            return result

        result["overall_passed"] = True
        return result


CONFIGS = ("0000", "1000", "0100", "0010", "0001", "1111")


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def template_batch(directory: Path, config: str) -> Path:
    matches = [p for p in directory.glob(f"*_{config}_50") if p.is_dir()]
    if len(matches) != 1:
        raise ValueError(f"Expected one {config} template batch in {directory}, found {len(matches)}")
    return matches[0]


def summarize_constraints(verdicts: dict[int, bool]) -> dict:
    ordered = sorted(verdicts)
    valid = [constraint_id for constraint_id in ordered if verdicts[constraint_id]]
    return {
        "total_constraints": len(ordered),
        "unit_valid_constraints": len(valid),
        "unit_valid_constraint_ids": valid,
        "unit_invalid_constraint_ids": [constraint_id for constraint_id in ordered if not verdicts[constraint_id]],
    }


def check_run(root: Path, input_model: str, run: int, validate_new) -> dict:
    group = f"taxi_ablation_{input_model}_{run}"
    inventor = root / "outputs/invention/inventor" / group
    selection = root / "design_and_setup/RQ2" / input_model / "template_selection"
    uv = read_json(selection / "uv_check" / f"run_{run}.json")
    sc = read_json(selection / "sc_check" / f"run_{run}.json")

    base = template_batch(inventor, "0000")
    base_verdicts = {r["base_template_id"]: r["overall_passed"] for r in uv["validation_results"]}
    base_ids = sorted(base_verdicts)
    if base_ids != list(range(1, 51)) or len(uv["validation_results"]) != 50:
        raise ValueError(f"Incomplete Base validation for {group}")
    base_templates = {i: read_json(base / f"template_{i}/template.json") for i in base_ids}
    sc_ids = set(sc["retained_base_template_ids"])
    uv_ids = set(uv["retained_base_template_ids"])
    if not sc_ids.issubset(base_ids) or uv_ids != {i for i in base_ids if base_verdicts[i]}:
        raise ValueError(f"Inconsistent Base selection IDs for {group}")

    new_template_verdicts: dict[str, bool] = {}
    report = {}
    for config in CONFIGS:
        variant = f"C2S_{config}"
        batch = template_batch(inventor, config)
        # Retained Base templates occupy the first slots in Base ID order.
        # Any newly generated templates follow them in the same batch.
        inherited = [i for i in base_ids if (config[0] == "0" or i in sc_ids)
                     and (config[1] == "0" or i in uv_ids)]
        directory = root / "constraints" / group / variant
        mapping = read_json(directory / "mapping.json")
        verdicts = {}
        for entry in mapping["constraints"]:
            if not entry["extracted"]:
                continue
            cid, tid = entry["constraint_id"], entry["source_template_id"]
            if cid in verdicts or not 1 <= tid <= len(base_ids):
                raise ValueError(f"Invalid constraint or source template ID in {directory}: {cid}, {tid}")
            for kind in ("xml", "py"):
                path = directory / kind / entry["files"][kind]
                if not path.is_file():
                    raise FileNotFoundError(path)
            path = batch / f"template_{tid}/template.json"
            template = read_json(path)
            if tid <= len(inherited):
                base_id = inherited[tid - 1]
                if template != base_templates[base_id]:
                    raise ValueError(f"{path} differs from its inherited Base template {base_id}")
                verdicts[cid] = base_verdicts[base_id]
            else:
                key = json.dumps([template["structure"], template["bfuncs"]], sort_keys=True)
                if key not in new_template_verdicts:
                    try:
                        new_template_verdicts[key] = validate_new(template)["overall_passed"]
                    except DeepSeekRequestError as error:
                        raise DeepSeekRequestError(f"{group}, {variant}, template {tid}: {error}") from None
                verdicts[cid] = new_template_verdicts[key]
        if len(verdicts) != mapping["metadata"]["total_extracted_constraints"]:
            raise ValueError(f"Unexpected number of extracted constraints in {directory}")
        report[variant] = summarize_constraints(verdicts)
    return report


def write_report(path: Path, report: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as tmp:
        draft = Path(tmp) / path.name
        draft.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        draft.replace(path)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True, help="Required. Official DeepSeek API model ID used for validation.")
    parser.add_argument("--input-model", choices=INPUT_MODELS, help="Source of constraints (default: both models).")
    parser.add_argument("--run", type=int, choices=(1, 2, 3), help="Check one run (default: all three).")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results/RQ2/quantity",
                        help="Root for <input-model>/constraint_check/unit_valid/run_<n>.json.")
    args = parser.parse_args()
    key = os.environ.get("DEEPSEEK_API_KEY")
    if not key and sys.stdin.isatty():
        key = getpass.getpass("DeepSeek API key (hidden): ")
    if not key or not key.strip():
        parser.error("Set DEEPSEEK_API_KEY or enter the key at the interactive prompt.")

    for source in ((args.input_model,) if args.input_model else INPUT_MODELS):
        for run in ((args.run,) if args.run else (1, 2, 3)):
            agent = Agent(model=OpenAILike(base_url=DEEPSEEK_URL, id=args.model, api_key=key.strip(), temperature=1.0),
                          add_history_to_messages=True, num_history_responses=1000, use_json_mode=True)
            validator = ConstraintSemanticValidator(ROOT / "inputs/taxi", agent)
            try:
                report = check_run(ROOT, source, run, validator.validate_constraint)
            except DeepSeekRequestError as error:
                parser.exit(1, f"{error}\n")
            target = args.output_dir / source / "constraint_check/unit_valid" / f"run_{run}.json"
            write_report(target, report)
            print(target)


if __name__ == "__main__":
    main()
