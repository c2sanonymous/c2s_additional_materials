from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid recorded in v1 is equal to the carid recorded in v2, so v1 and v2 belong to the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in v2 is exactly one greater than the grpid recorded in v1, so v2 is the consecutive context after v1 in that taxi's context sequence."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamp recorded in v2 is strictly greater than the timestamp recorded in v1."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

