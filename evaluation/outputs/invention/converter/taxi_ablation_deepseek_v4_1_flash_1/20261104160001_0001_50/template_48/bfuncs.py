from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 immediately follows v1 in that taxi's sequence (their grpid values differ by exactly 1)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference from v1 to v2 is positive and within a certain short time interval, and the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the magnitude of the difference between the velocity vector formed from the speed and direction of v1 and the velocity vector formed from the speed and direction of v2, divided by the timestamp difference from v1 to v2, does not exceed a certain plausible maximum acceleration"""
    return sqrt(pow(var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"])), 2) + pow(var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"])), 2)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3

