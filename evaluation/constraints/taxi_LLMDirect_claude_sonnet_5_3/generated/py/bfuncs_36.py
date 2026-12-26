from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same vehicle"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3 are consecutive records of that vehicle in sequence"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v1 and v3 does not differ from the sum of distances implied by the speed in v1 and the time difference from v1 to v2 plus the speed in v2 and the time difference from v2 to v3 by more than a certain tolerance margin"""
    return abs((6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) - (var_bindings["v1"]["speed"] * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60) + var_bindings["v2"]["speed"] * (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) / (60 * 60))) <= 1.0

