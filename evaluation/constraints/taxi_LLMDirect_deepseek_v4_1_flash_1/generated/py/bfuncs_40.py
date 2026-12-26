from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1"""
    return var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the duration between v2.timestamp and v1.timestamp is sufficiently small"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 3.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are positive"""
    return ((var_bindings["v1"]["speed"] > 0)) and ((var_bindings["v2"]["speed"] > 0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the position recorded in v1 and the position recorded in v2 is positive"""
    return ((var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"])) or ((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]))

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v1.direction and v2.direction is not a straight angle (i.e., the two headings are not opposite)"""
    return abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360 != 180

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the bearing of the displacement from the position recorded in v1 to the position recorded in v2 lies on the shorter circular arc between v1.direction and v2.direction"""
    return ((degrees(acos(cos(radians(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), (cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) - var_bindings["v1"]["direction"])))) <= degrees(acos(cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])))))) and ((degrees(acos(cos(radians(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), (cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) - var_bindings["v2"]["direction"])))) <= degrees(acos(cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))))))

