from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 immediately follows v1 in that taxi's sequence (their grpid values differ by exactly 1)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 belong to the same taxi and v3 immediately follows v2 in that taxi's sequence (their grpid values differ by exactly 1)"""
    return (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the time gap from v1 to v2 and the time gap from v2 to v3 does not exceed a certain small upper bound"""
    return abs((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= _N_THRESHOLD_1

