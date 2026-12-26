from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between the GPS positions of v1 and v2 does not exceed a certain value"""
    return pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions of v1 and v2 does not exceed a certain small value"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute value of the projection of the vector from v1 to v2 onto the direction of v1 does not exceed a certain small value (the two contexts are approximately side-by-side along v1's direction)"""
    return abs((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * cos(radians(var_bindings["v1"]["direction"])) + (var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v1"]["direction"]))) <= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1 and v2 have non-negligible motion (their instantaneous speeds exceed a certain low threshold)"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_5) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_5)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the instantaneous speeds of v1 and v2 exceeds a certain value"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) > _N_THRESHOLD_6

