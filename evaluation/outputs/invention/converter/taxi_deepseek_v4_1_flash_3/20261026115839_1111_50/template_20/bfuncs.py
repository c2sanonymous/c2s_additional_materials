from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1's instantaneous speed exceeds a certain high-speed threshold"""
    return var_bindings["v1"]["speed"] > _N_THRESHOLD_1

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same time period (their timestamps differ by no more than a certain value)"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between the GPS positions of v1 and v2 does not exceed a certain value"""
    return sqrt(pow((var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]) * 111, 2) + pow((var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]) * 111 * cos(radians(var_bindings["v1"]["latitude"])), 2)) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions of v1 and v2 does not exceed a certain value"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_4

