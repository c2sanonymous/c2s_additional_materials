from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid, i.e., v1 and v2 record the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediately following record of the same taxi: v2.grpid equals v1.grpid plus 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the time difference v2.timestamp minus v1.timestamp is positive and sufficiently small"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 2.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently low"""
    return var_bindings["v1"]["speed"] <= 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently low"""
    return var_bindings["v2"]["speed"] <= 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between v1.direction and v2.direction is significantly large"""
    return abs(degrees(atan2(sin(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))))) > 30.0

