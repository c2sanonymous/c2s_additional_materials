from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is the same as the carid recorded in v2, the grpid recorded in v2 exceeds the grpid recorded in v1 by an amount within a certain bounded range, the speed recorded in v1 is sufficiently high, and the speed recorded in v2 is sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + _N_THRESHOLD_1) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + _N_THRESHOLD_2) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_4))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the circular difference between the direction recorded in v2 and the direction recorded in v1 to the difference between the timestamp recorded in v2 and the timestamp recorded in v1 does not exceed a certain reasonable upper bound"""
    return min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360, 360 - (abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_5

