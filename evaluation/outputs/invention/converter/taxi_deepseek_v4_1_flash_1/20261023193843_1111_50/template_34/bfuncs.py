from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the id of v1 is less than the id of v2"""
    return var_bindings["v1"]["id"] < var_bindings["v2"]["id"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 is less than or equal to the timestamp of v2"""
    return var_bindings["v1"]["timestamp"] <= var_bindings["v2"]["timestamp"]

