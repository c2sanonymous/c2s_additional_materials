from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, and v2 is the consecutive context immediately after v1 for that taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1, and the timestamp interval between v1 and v2 is sufficiently short"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 50.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speed in v2 is sufficiently low"""
    return var_bindings["v2"]["speed"] <= 10.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """there exists a context immediately after v2 for the same taxi whose timestamp is later than that of v2 by a sufficiently short interval, whose recorded speed is sufficiently high, and whose recorded direction has an absolute circular difference from the direction in v1 that is sufficiently close to 180 degrees"""
    return (var_bindings["v2"]["speed"] >= 50.0) and (abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= 45.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speed in v2 is sufficiently low"""
    return var_bindings["v2"]["speed"] <= 10.0

