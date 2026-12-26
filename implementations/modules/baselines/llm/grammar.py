from __future__ import annotations


# The constraint template grammar is defined by STRUCTURE_GRAMMAR and BODY_GRAMMAR in modules/invention/grammars.py.
# LLM-Direct uses the grammar below to check the syntax of predicate bodies after parameter instantiation.
CONCRETE_BODY_GRAMMAR = r"""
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

str_cmp_expr: str_field STR_CMP_OP str_target_expr       -> prod_str_cmp_expr_1
        | str_target_expr STR_CMP_OP str_field           -> prod_str_cmp_expr_2

str_field: "v" NATURAL "." CUSTOM_STR_FIELD_NAME        -> prod_str_field
str_target_expr: ESCAPED_STRING                          -> prod_str_target_literal
        | str_field                                      -> prod_str_target_field

num_cmp_expr: num_expr NUM_CMP_OP num_expr               -> prod_num_cmp_expr_2

num_expr: num_term "+" num_expr                          -> prod_num_add
        | num_term "-" num_expr                          -> prod_num_sub
        | num_term                                       -> prod_num_term_single

num_term: num_factor "×" num_term                        -> prod_num_mul
        | num_factor "÷" num_term                        -> prod_num_div
        | num_factor "%" num_term                        -> prod_num_mod
        | num_factor                                     -> prod_num_factor_single

num_factor: "-" num_expr                                 -> prod_num_factor_neg
        | "(" num_expr ")"                              -> prod_num_factor_paren
        | math_func_expr                                 -> prod_num_factor_math_func
        | num_field                                      -> prod_num_factor_field
        | SIGNED_NUMBER                                  -> prod_num_factor_literal

math_func_expr: "abs" "(" num_expr ")"                  -> prod_math_func_abs
        | "sin" "(" num_expr ")"                        -> prod_math_func_sin
        | "asin" "(" num_expr ")"                       -> prod_math_func_asin
        | "cos" "(" num_expr ")"                        -> prod_math_func_cos
        | "acos" "(" num_expr ")"                       -> prod_math_func_acos
        | "tan" "(" num_expr ")"                        -> prod_math_func_tan
        | "atan" "(" num_expr ")"                       -> prod_math_func_atan
        | "atan2" "(" num_expr "," num_expr ")"         -> prod_math_func_atan2
        | "degrees" "(" num_expr ")"                    -> prod_math_func_degrees
        | "radians" "(" num_expr ")"                    -> prod_math_func_radians
        | "pow" "(" num_expr "," SIGNED_NUMBER ")"      -> prod_math_func_pow
        | "sqrt" "(" num_expr ")"                       -> prod_math_func_sqrt
        | "cbrt" "(" num_expr ")"                       -> prod_math_func_cbrt
        | "exp" "(" num_expr ")"                        -> prod_math_func_exp
        | "log" "(" num_expr ")"                        -> prod_math_func_log
        | "log10" "(" num_expr ")"                      -> prod_math_func_log10
        | "log1p" "(" num_expr ")"                      -> prod_math_func_log1p
        | "min" "(" num_expr "," num_expr ")"           -> prod_math_func_min
        | "max" "(" num_expr "," num_expr ")"           -> prod_math_func_max

num_field: "v" NATURAL "." CUSTOM_NUM_FIELD_NAME        -> prod_num_field

NATURAL: /0|[1-9]\d*/
ESCAPED_STRING: "'" (_STRING_ESC_INNER | /^/) "'"
STR_CMP_OP: /==|!=/
NUM_CMP_OP: /==|!=|<=|>=|<|>/
CUSTOM_STR_FIELD_NAME: /{str_field_name_regex}/
CUSTOM_NUM_FIELD_NAME: /{num_field_name_regex}/

%import common._STRING_ESC_INNER
%import common.SIGNED_NUMBER
%import common.WS
%ignore WS
"""
