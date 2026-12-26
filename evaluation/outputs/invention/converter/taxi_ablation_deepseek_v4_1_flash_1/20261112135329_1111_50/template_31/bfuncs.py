from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 immediately follows v1 in that taxi's sequence, i.e., their grpid values differ by exactly 1 with grpid(v2) = grpid(v1) + 1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference from v1 to v2, computed as timestamp(v2) - timestamp(v1), is positive and lies within a plausible consecutive-sampling interval bounded below by a small positive minimum and above by a finite maximum"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] >= _N_THRESHOLD_1) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_2))

