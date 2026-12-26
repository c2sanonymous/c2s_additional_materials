from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2's grpid equals v1's grpid plus one, and the timestamp difference between v2 and v1 is positive and within a certain short time window"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both the speed recorded in v1 and the speed recorded in v2 are sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic positions of v1 and v2 are distinct"""
    return (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"]) or (var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between the direction recorded in v1 and the direction recorded in v2, divided by the haversine distance computed from v1's and v2's longitudes and latitudes, does not exceed a certain maximum curvature bound"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) <= _N_THRESHOLD_3

