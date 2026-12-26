from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis, i.e., v1.carid is not equal to v2.carid"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is sufficiently small, meaning the two contexts are recorded within approximately the same time period"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 50.0) and (var_bindings["v2"]["speed"] >= 50.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between v1.direction and v2.direction is sufficiently small, meaning the two taxis are driving in nearly the same direction"""
    return abs(degrees(atan2(sin(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))))) <= 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute value of the longitudinal displacement from the position recorded in v1 to the position recorded in v2, computed by projecting the displacement vector onto the average heading of v1.direction and v2.direction, is sufficiently small"""
    return abs((((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320.0 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2))) * sin(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"]))))) + ((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540.0 * cos(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"])))))) <= 10.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute value of the lateral displacement from the position recorded in v1 to the position recorded in v2, measured perpendicular to the same average heading of v1.direction and v2.direction, is at least a certain lateral clearance threshold"""
    return abs((((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320.0 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2))) * cos(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"]))))) - ((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540.0 * sin(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"])))))) >= 3.0

