from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is not the empty string"""
    return var_bindings["v1"]["carid"] != ''

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid recorded in v1 is greater than or equal to zero"""
    return var_bindings["v1"]["grpid"] >= 0

