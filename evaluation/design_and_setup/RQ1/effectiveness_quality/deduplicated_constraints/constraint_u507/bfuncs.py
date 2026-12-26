from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different vehicles"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the spatial distance between the GPS locations of v1 and v2 is below a certain threshold"""
    return 6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) < 0.1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps of v1 and v2 is below a certain threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) < 5.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference in direction between v1 and v2 is close to 180 degrees (within a certain range around 180 degrees)"""
    return abs(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) - 180) <= 30.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 or the speed in v2 is below a certain threshold"""
    return (var_bindings["v1"]["speed"] < 25.0) or (var_bindings["v2"]["speed"] < 25.0)

