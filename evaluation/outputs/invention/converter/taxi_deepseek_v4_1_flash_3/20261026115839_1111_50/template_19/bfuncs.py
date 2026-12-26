from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 are pairwise distinct contexts"""
    return (var_bindings["v1"]["id"] != var_bindings["v2"]["id"]) and ((var_bindings["v2"]["id"] != var_bindings["v3"]["id"]) and (var_bindings["v1"]["id"] != var_bindings["v3"]["id"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1, v2, and v3 are pairwise different"""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]) and (var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v3 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between v1 and v2 does not exceed a certain value"""
    return pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2) <= _N_THRESHOLD_3

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between v1 and v3 does not exceed a certain value"""
    return pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v3"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"]), 2) <= _N_THRESHOLD_4

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the instantaneous speed of v1 exceeds a certain high-speed threshold"""
    return var_bindings["v1"]["speed"] > _N_THRESHOLD_5

