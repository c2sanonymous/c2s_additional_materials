from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi (the carid recorded in v1 equals the carid recorded in v2 and equals the carid recorded in v3)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate next context after v1 and v3 is the immediate next context after v2 (the grpid recorded in v2 equals the grpid recorded in v1 plus one, and the grpid recorded in v3 equals the grpid recorded in v2 plus one)"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the turning rate from v1 to v2 (the circular angular difference between the direction recorded in v2 and the direction recorded in v1, divided by the timestamp difference between v2 and v1) and the turning rate from v2 to v3 (the circular angular difference between the direction recorded in v3 and the direction recorded in v2, divided by the timestamp difference between v3 and v2) does not exceed a certain upper bound representative of the maximum plausible angular jerk a taxi can exhibit across two consecutive sampling intervals"""
    return abs((min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - (min(abs(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]))) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1

