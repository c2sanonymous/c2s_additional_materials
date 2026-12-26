from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the consecutive context after v1 and v3 is the consecutive context after v2"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_1) and (var_bindings["v3"]["speed"] > _N_THRESHOLD_1))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference between v2 and v1 is positive and the timestamp difference between v3 and v2 is positive"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) > 0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the ratio of the absolute angular difference between the directions recorded in v1 and v2 to the timestamp difference between v2 and v1 and the ratio of the absolute angular difference between the directions recorded in v2 and v3 to the timestamp difference between v3 and v2 does not exceed a certain upper bound"""
    return abs(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= _N_THRESHOLD_2

