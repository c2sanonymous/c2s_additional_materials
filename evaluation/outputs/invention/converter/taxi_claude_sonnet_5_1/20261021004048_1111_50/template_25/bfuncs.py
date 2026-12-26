from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 differs from the carid of v2"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamp of v1 and the timestamp of v2 does not exceed a certain small temporal threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain small threshold indicating same-direction travel"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average of the speed recorded in v1 and the speed recorded in v2 exceeds a certain moderate threshold"""
    return (var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 > _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the haversine distance computed from the geographic coordinates of v1 and v2 to the average of the speed recorded in v1 and the speed recorded in v2 is not less than a certain minimum following-time threshold"""
    return (2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) / ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) >= _N_THRESHOLD_4

