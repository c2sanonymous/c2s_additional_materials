from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid and v2.grpid equals v1.grpid + 1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and the duration between v2.timestamp and v1.timestamp is sufficiently small"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 5.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently low and v2.speed is sufficiently high compared to v1.speed"""
    return (var_bindings["v1"]["speed"] <= 5.0) and ((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) >= 15.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the position recorded in v1 and the position recorded in v2 is positive"""
    return ((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"])) or ((var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"]))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v2.direction and the bearing of the displacement from the position recorded in v1 to the position recorded in v2 does not exceed a certain threshold"""
    return min(abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))) + 360) % 360)) % 360), 360 - abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))) + 360) % 360)) % 360)) <= 30.0

