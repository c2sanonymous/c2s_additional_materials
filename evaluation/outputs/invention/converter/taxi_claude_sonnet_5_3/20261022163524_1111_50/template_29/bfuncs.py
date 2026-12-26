from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is different from the carid recorded in v2"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v3 equals the carid recorded in v1 and the grpid recorded in v3 equals the grpid recorded in v1 plus one"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and (var_bindings["v3"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v4 equals the carid recorded in v2 and the grpid recorded in v4 equals the grpid recorded in v2 plus one"""
    return (var_bindings["v4"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v4"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps recorded in v1 and v2 is sufficiently small"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the absolute difference between the haversine distance computed from the longitude and latitude recorded in v3 and v4 and the haversine distance computed from the longitude and latitude recorded in v1 and v2, to the average of the timestamp difference between v3 and v1 and the timestamp difference between v4 and v2, does not exceed the sum of the average of the speed recorded in v1 and the speed recorded in v3, and the average of the speed recorded in v2 and the speed recorded in v4"""
    return abs((2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2), 2)))) - (2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) / ((((var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) + (var_bindings["v4"]["timestamp"] - var_bindings["v2"]["timestamp"])) / 2) / 3600) <= ((var_bindings["v1"]["speed"] + var_bindings["v3"]["speed"]) / 2) + ((var_bindings["v2"]["speed"] + var_bindings["v4"]["speed"]) / 2) + _N_THRESHOLD_2

