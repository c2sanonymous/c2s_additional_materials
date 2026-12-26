from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis, i.e., v1.carid is not equal to v2.carid"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is sufficiently small"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 60.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the position recorded in v1 and the position recorded in v2 is at least a certain safety distance threshold that is larger when the higher of v1.speed and v2.speed is larger"""
    return (2 * 6371.0 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) >= 0.5 + 0.02 * max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

