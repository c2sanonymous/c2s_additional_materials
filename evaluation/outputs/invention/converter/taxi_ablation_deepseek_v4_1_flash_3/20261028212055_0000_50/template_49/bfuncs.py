from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is exactly one greater than the grpid of v1, the timestamp of v1 is earlier than the timestamp of v2 with a positive elapsed time within a sufficiently short interval, and the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the square root of the sum of the squared longitudinal acceleration and the squared lateral acceleration does not exceed a certain maximum plausible combined acceleration bound, where the longitudinal acceleration is the absolute difference between the speeds recorded in v1 and v2 divided by the elapsed time from v1 to v2, and the lateral acceleration is the product of the average of the two recorded speeds and the circular absolute difference between the directions recorded in v1 and v2 divided by that elapsed time, after converting distance, speed, time, and angular units consistently"""
    return sqrt(pow(abs((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) * (1000 / 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2) + pow(((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (1000 / 3600) * radians(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]), 2)) <= _N_THRESHOLD_3

