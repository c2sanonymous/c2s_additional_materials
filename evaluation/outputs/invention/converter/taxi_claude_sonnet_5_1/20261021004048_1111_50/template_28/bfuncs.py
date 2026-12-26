from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1, the carid of v2, and the carid of v3 are mutually distinct (all three differ from each other)"""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and (var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamp of v1 and the timestamp of v2 does not exceed a certain small temporal threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates of v1 and v2 does not exceed a certain small proximity threshold"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 does not exceed a certain sufficiently low threshold indicating near-standstill congestion"""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v3 exceeds a certain sufficiently high threshold"""
    return var_bindings["v3"]["speed"] > _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamp of v1 and the timestamp of v3 does not exceed a certain small temporal threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates of v1 and v3 does not exceed a certain small proximity threshold"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 does not exceed a certain sufficiently low threshold indicating near-standstill congestion"""
    return var_bindings["v2"]["speed"] <= _N_THRESHOLD_3

