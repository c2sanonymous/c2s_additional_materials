from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 have the same carid, v2.grpid equals v1.grpid plus one, and v3.grpid equals v2.grpid plus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp, v3.timestamp is greater than v2.timestamp, and v3.timestamp minus v1.timestamp is within a sufficiently short collection window"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v3 are both sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v3"]["speed"] >= _N_THRESHOLD_2)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between v1.direction and v3.direction is within a narrow tolerance of 180 degrees"""
    return abs(abs((var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"] + 180) % 360 - 180) - 180) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is substantially lower than both v1.speed and v3.speed"""
    return (var_bindings["v2"]["speed"] <= var_bindings["v1"]["speed"] - _N_THRESHOLD_4) and (var_bindings["v2"]["speed"] <= var_bindings["v3"]["speed"] - _N_THRESHOLD_4)

