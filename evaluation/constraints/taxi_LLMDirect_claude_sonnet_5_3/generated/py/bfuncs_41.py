from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 belong to the same vehicle"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v3"]["carid"] == var_bindings["v4"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, v4 are consecutive records of that vehicle in sequence"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and ((var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1) and (var_bindings["v4"]["grpid"] - var_bindings["v3"]["grpid"] == 1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is near zero"""
    return var_bindings["v1"]["speed"] <= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is near zero"""
    return var_bindings["v2"]["speed"] <= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v3 is near zero"""
    return var_bindings["v3"]["speed"] <= 0.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v4 is near zero"""
    return var_bindings["v4"]["speed"] <= 0.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v1 and v4 does not exceed a certain small distance threshold"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) <= 1.0

