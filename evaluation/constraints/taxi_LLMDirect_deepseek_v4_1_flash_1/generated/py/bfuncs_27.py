from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid is not equal to v2.carid"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is sufficiently small"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """based on v1.speed, v1.direction, v2.speed, and v2.direction, the distance between the positions recorded in v1 and v2 is decreasing"""
    return ((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2))) * (var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"]))) + ((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 111320) * (var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"]))) < 0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the estimated time until the two vehicles would occupy the same position, assuming their velocity vectors remain constant, is at least a certain minimum time-to-collision threshold"""
    return -(((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2))) * (var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"]))) + ((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 111320) * (var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"])))) >= 1.0 * (((var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"]))) * (var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"])))) + ((var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"]))) * (var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])) - var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"])))))

