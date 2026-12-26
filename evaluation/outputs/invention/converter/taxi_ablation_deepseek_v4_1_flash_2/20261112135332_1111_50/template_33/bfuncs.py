from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, v2's grpid equals v1's grpid plus one, and v3's grpid equals v2's grpid plus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both timestamp differences (v2.timestamp - v1.timestamp) and (v3.timestamp - v2.timestamp) are positive and within a certain short time window"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and (((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) > 0) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v3"]["speed"] > _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the angular rate from v1 to v2, computed as the smaller angular difference between v1's direction and v2's direction divided by (v2.timestamp - v1.timestamp), and the angular rate from v2 to v3, computed as the smaller angular difference between v2's direction and v3's direction divided by (v3.timestamp - v2.timestamp), divided by the average of the two timestamp differences, does not exceed a certain maximum angular acceleration bound"""
    return abs(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) + (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / 2) <= _N_THRESHOLD_3

