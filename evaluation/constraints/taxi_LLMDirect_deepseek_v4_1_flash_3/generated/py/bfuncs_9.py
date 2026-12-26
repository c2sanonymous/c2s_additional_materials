from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 report the same carid (i.e., they belong to the same taxi)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1 (v2 is the immediate successor of v1 in the same taxi's sequence)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the difference v2.timestamp - v1.timestamp is positive and sufficiently small."""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the arithmetic mean of v1.speed and v2.speed is greater than a certain sufficiently high speed threshold."""
    return (var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 > 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the lateral acceleration implied by turning from v1.direction to v2.direction, computed as the product of the mean speed and the absolute angular difference between these directions (normalized to the smaller angle, within [0, 180] degrees), divided by (v2.timestamp - v1.timestamp), does not exceed a certain lateral acceleration threshold."""
    return ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (radians(min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= 6.0

