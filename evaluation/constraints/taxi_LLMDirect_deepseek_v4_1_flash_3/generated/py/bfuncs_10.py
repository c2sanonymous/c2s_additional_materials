from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1, meaning they are consecutive records of the same taxi"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the difference between v2.timestamp and v1.timestamp is positive and sufficiently small"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0)) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 2.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 10.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction reported in v2 and the bearing angle calculated from v1's longitude and latitude to v2's longitude and latitude does not exceed a certain angular threshold"""
    return min(abs(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) % 360, 360 - (abs(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) % 360)) <= 45.0

