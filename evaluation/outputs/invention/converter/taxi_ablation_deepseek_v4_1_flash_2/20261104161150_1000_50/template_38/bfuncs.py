from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2's grpid equals v1's grpid plus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference between v2 and v1 is positive and within a certain short time window"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average of the speeds recorded in v1 and v2 is sufficiently high"""
    return (var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 >= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of the average of the speeds recorded in v1 and v2 and the smaller angular difference between the directions recorded in v1 and v2 divided by the timestamp difference between v2 and v1 does not exceed a certain maximum lateral acceleration bound"""
    return ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3

