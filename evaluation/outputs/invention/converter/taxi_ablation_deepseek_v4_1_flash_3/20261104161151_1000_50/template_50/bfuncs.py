from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 differs from the grpid of v1 by an integer from 2 to 4, the timestamp of v2 is later than the timestamp of v1 with a positive elapsed time within a certain short interval, and the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of the average of the speeds recorded in v1 and v2 and the circular absolute difference between the directions recorded in v1 and v2 divided by the elapsed time from v1 to v2, after converting speed, angle, and time units consistently, does not exceed a certain maximum plausible average lateral acceleration bound"""
    return ((((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (1000 / 3600) * (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) * (3.141592653589793 / 180))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= _N_THRESHOLD_3

