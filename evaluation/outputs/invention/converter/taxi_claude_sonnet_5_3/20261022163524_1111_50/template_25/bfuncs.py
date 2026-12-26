from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is different from the carid recorded in v2"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps recorded in v1 and v2 is sufficiently small"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular angular difference between the direction recorded in v1 and the direction recorded in v2 is sufficiently small"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is significantly greater than zero"""
    return var_bindings["v1"]["speed"] >= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is significantly greater than zero"""
    return var_bindings["v2"]["speed"] >= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the longitude and latitude recorded in v1 and the longitude and latitude recorded in v2 is not less than a value proportional to the average of the speed recorded in v1 and the speed recorded in v2"""
    return 2 * 6371 * atan2(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) / 2), 2)), sqrt(1 - (pow(sin((radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) / 2), 2)))) >= _N_THRESHOLD_5 * ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2)

