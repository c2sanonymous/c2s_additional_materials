from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 differs from the carid of v2 (v1 and v2 belong to different vehicles)"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is strictly greater than the timestamp of v1 (v2 is recorded after v1)"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the difference between the timestamp of v2 and the timestamp of v1 does not exceed a certain small temporal window"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates (longitude and latitude) of v1 and v2 does not exceed a certain small proximity threshold"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 does not exceed a certain sufficiently low threshold indicating near-standstill congestion"""
    return var_bindings["v1"]["speed"] <= _N_THRESHOLD_3

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 does not exceed a certain sufficiently high threshold"""
    return var_bindings["v2"]["speed"] <= _N_THRESHOLD_4

