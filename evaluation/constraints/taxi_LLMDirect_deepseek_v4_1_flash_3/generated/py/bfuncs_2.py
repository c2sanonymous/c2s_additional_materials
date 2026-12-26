from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently low"""
    return var_bindings["v1"]["speed"] <= 10.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference v2.timestamp - v1.timestamp is positive and sufficiently small"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 5.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between v1's GPS location (longitude and latitude) and v2's GPS location does not exceed a certain small distance"""
    return (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) <= 0.05

