from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 is the immediately following context of v1 (their grpid values differ by 1), v1's timestamp is earlier than v2's timestamp with a positive elapsed time within a sufficiently short interval, and the spatial distance between the GPS locations of v1 and v2 does not exceed a sufficiently small distance bound"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2)) <= _N_THRESHOLD_2))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 and the speed recorded in v2 both do not exceed a sufficiently low speed bound"""
    return (var_bindings["v1"]["speed"] <= _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_3)

