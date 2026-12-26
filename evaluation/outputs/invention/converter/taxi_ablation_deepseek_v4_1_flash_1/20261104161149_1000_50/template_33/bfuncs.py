from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and the grpid value of v2 is greater than the grpid value of v1 by more than 1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] > var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 belongs to the same taxi as v1 and v2, and the grpid value of v3 is strictly greater than the grpid value of v1 and strictly less than the grpid value of v2"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and ((var_bindings["v3"]["grpid"] > var_bindings["v1"]["grpid"]) and (var_bindings["v3"]["grpid"] < var_bindings["v2"]["grpid"]))

