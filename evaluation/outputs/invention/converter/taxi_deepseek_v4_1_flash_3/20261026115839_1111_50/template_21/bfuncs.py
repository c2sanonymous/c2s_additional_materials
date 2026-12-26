from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v3 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v3"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v4 belong to the same taxi"""
    return var_bindings["v2"]["carid"] == var_bindings["v4"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 and v4 belong to different taxis"""
    return var_bindings["v3"]["carid"] != var_bindings["v4"]["carid"]

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 and v4 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v3"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 occurs later than v1"""
    return var_bindings["v3"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v4 occurs later than v2"""
    return var_bindings["v4"]["timestamp"] > var_bindings["v2"]["timestamp"]

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between v1 and v2 does not exceed a certain value"""
    return pow(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"], 2) + pow(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"], 2) <= _N_THRESHOLD_2

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between v3 and v4 does not exceed a certain value"""
    return pow(var_bindings["v3"]["latitude"] - var_bindings["v4"]["latitude"], 2) + pow(var_bindings["v3"]["longitude"] - var_bindings["v4"]["longitude"], 2) <= _N_THRESHOLD_2

def bfunc_11(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions of v1 and v2 does not exceed a certain small value"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_3

def bfunc_12(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions of v3 and v4 does not exceed a certain small value"""
    return min(abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_3

def bfunc_13(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the projection of the vector from v1 to v2 onto the direction of v1 is positive"""
    return (var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * cos(radians(var_bindings["v1"]["direction"])) + (var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v1"]["direction"])) > 0

def bfunc_14(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the projection of the vector from v4 to v3 onto the direction of v4 is positive"""
    return (var_bindings["v3"]["latitude"] - var_bindings["v4"]["latitude"]) * cos(radians(var_bindings["v4"]["direction"])) + (var_bindings["v3"]["longitude"] - var_bindings["v4"]["longitude"]) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["direction"])) > 0

