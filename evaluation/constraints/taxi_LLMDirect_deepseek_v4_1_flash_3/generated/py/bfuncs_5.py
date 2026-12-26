from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1, i.e., they are consecutive records of the same taxi."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds reported in v1 and v2 are both sufficiently high."""
    return (var_bindings["v1"]["speed"] >= 10.0) and (var_bindings["v2"]["speed"] >= 10.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2.timestamp and v1.timestamp is positive and sufficiently small."""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 10.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the reported directions in v1 and v2 divided by the time difference between v2.timestamp and v1.timestamp does not exceed a certain angular rate threshold."""
    return abs(degrees(atan2(sin(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 30.0

