from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle (v1.carid equals v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next context after v1 for the same vehicle (v2.grpid equals v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the duration between v2.timestamp and v1.timestamp is sufficiently small"""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 20.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 50.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is sufficiently low compared to v1.speed"""
    return var_bindings["v2"]["speed"] <= var_bindings["v1"]["speed"] * 0.5

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v1.direction and the bearing of the displacement from the position recorded in v1 to the position recorded in v2 does not exceed a certain threshold"""
    return abs((var_bindings["v1"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 540) % 360 - 180) <= 45.0

