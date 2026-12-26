from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (the carid of v1 equals the carid of v2)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are distinct contexts (the id of v1 differs from the id of v2)"""
    return var_bindings["v1"]["id"] != var_bindings["v2"]["id"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v1 is not equal to the grpid of v2"""
    return var_bindings["v1"]["grpid"] != var_bindings["v2"]["grpid"]

