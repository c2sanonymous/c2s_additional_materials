from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has the immediately subsequent grpid after v1, and v3 has the immediately subsequent grpid after v2"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 occurs after v1 in time, and v3 occurs after v2 in time"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 5.0) and ((var_bindings["v2"]["speed"] > 5.0) and (var_bindings["v3"]["speed"] > 5.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular differences among the directions recorded in v1, v2, and v3, accounting for wraparound at 360 degrees, are within a small angular range"""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 45.0) and ((min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) <= 45.0) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"])) <= 45.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the geographic bearing from the position in v1 to the position in v3 and each of the directions recorded in v1, v2, and v3, accounting for wraparound at 360 degrees, is within a certain acceptable range"""
    return (min(abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"]), 360 - abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v1"]["direction"])) <= 45.0) and ((min(abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v2"]["direction"]), 360 - abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v2"]["direction"])) <= 45.0) and (min(abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v3"]["direction"]), 360 - abs(((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - var_bindings["v3"]["direction"])) <= 45.0))

