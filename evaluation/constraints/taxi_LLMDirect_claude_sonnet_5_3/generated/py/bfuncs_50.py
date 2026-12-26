from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v3 belong to different vehicles"""
    return var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v4 belong to the same vehicle"""
    return var_bindings["v2"]["carid"] == var_bindings["v4"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v4 are consecutive records of that vehicle"""
    return abs(var_bindings["v2"]["grpid"] - var_bindings["v4"]["grpid"]) == 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within a sufficiently small time window"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 and v4 are within a sufficiently small time window"""
    return abs(var_bindings["v3"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= 0.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v1 and v2 is sufficiently small"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) <= 1.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v3 and v4 is sufficiently small"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2)))) <= 1.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently low"""
    return var_bindings["v1"]["speed"] <= 2.0

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v3 is sufficiently low"""
    return var_bindings["v3"]["speed"] <= 2.0

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 3.0

def bfunc_11(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v4 is sufficiently low"""
    return var_bindings["v4"]["speed"] <= 2.0

