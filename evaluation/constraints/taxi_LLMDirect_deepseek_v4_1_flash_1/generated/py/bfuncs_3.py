from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1"""
    return var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2.timestamp and v1.timestamp is sufficiently small"""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 2.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 30.0) and (var_bindings["v2"]["speed"] >= 30.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v1.direction and the bearing of the displacement from v1's position to v2's position does not exceed a certain threshold"""
    return 180 - abs((abs(var_bindings["v1"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) % 360) - 180) <= 45.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v2.direction and the bearing of the displacement from v1's position to v2's position does not exceed a certain threshold"""
    return 180 - abs((abs(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) % 360) - 180) <= 45.0

