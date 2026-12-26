from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid is not equal to v2.carid"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is sufficiently small"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the position recorded in v1 and the position recorded in v2 is positive"""
    return ((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"]))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the magnitude of the difference between the velocity vector of v1 and the velocity vector of v2 (derived from speed and direction) divided by the geographic distance between the positions of v1 and v2 does not exceed a certain threshold"""
    return sqrt((var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"])) - var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"]))) * (var_bindings["v1"]["speed"] * sin(radians(var_bindings["v1"]["direction"])) - var_bindings["v2"]["speed"] * sin(radians(var_bindings["v2"]["direction"]))) + (var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"])) - var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"]))) * (var_bindings["v1"]["speed"] * cos(radians(var_bindings["v1"]["direction"])) - var_bindings["v2"]["speed"] * cos(radians(var_bindings["v2"]["direction"])))) / (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) <= 10000.0

