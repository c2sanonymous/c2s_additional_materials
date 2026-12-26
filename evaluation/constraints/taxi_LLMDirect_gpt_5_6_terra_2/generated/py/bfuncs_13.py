from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has the immediately subsequent grpid after v1, and v2 occurs after v1 in time"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 has the immediately subsequent grpid after v2, and v3 occurs after v2 in time"""
    return (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 0.0) and ((var_bindings["v2"]["speed"] > 0.0) and (var_bindings["v3"]["speed"] > 0.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are not significantly different"""
    return (abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 20.0) and ((abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 20.0) and (abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 20.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the geographic bearing from the position in v1 to the position in v2 and the geographic bearing from the position in v2 to the position in v3, accounting for wraparound at 360 degrees, is within a small angular range"""
    return abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 180) % 360 - 180) <= 45.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the direction recorded in v2 and the geographic bearing from the position in v1 to the position in v3, accounting for wraparound at 360 degrees, is within a certain acceptable range"""
    return abs((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v2"]["direction"] + 180) % 360 - 180) <= 45.0

