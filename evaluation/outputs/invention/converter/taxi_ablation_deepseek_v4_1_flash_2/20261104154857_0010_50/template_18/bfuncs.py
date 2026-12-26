from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2's grpid equals v1's grpid plus two"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference between v2 and v1 is positive and within a certain short time window"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] > _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] > _N_THRESHOLD_3

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic positions of v1 and v2 are distinct"""
    return (abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]) > _N_THRESHOLD_4) or (abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]) > _N_THRESHOLD_4)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between the direction recorded in v1 and the bearing computed from v1's and v2's longitudes and latitudes does not exceed a certain angular bound"""
    return min(abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_6

