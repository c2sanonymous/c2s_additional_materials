from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, v2 is the context immediately following v1 (v2.grpid = v1.grpid + 1), and v3 is the context immediately following v2 (v3.grpid = v2.grpid + 1)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp differences (v2.timestamp - v1.timestamp) and (v3.timestamp - v2.timestamp) are both positive and within a certain short time window"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= _N_THRESHOLD_1)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the average acceleration from v1 to v2, (v2.speed - v1.speed)/(v2.timestamp - v1.timestamp), and the average acceleration from v2 to v3, (v3.speed - v2.speed)/(v3.timestamp - v2.timestamp), divided by the average of the two elapsed time intervals, does not exceed a certain maximum jerk bound"""
    return abs((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (var_bindings["v3"]["speed"] - var_bindings["v2"]["speed"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) + (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / 2) <= _N_THRESHOLD_2

