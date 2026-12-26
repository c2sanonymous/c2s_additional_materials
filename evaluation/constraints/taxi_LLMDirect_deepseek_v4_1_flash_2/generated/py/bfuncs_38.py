from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is exactly one greater than the grpid of v1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is greater than the timestamp of v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference (v2.timestamp - v1.timestamp) is greater than a certain minimum duration"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0.5

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference (v2.timestamp - v1.timestamp) is no greater than a certain maximum sampling interval"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 60.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed of v1 and the speed of v2 are both above a certain low positive speed threshold"""
    return (var_bindings["v1"]["speed"] > 1.0) and (var_bindings["v2"]["speed"] > 1.0)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS location (longitude, latitude) of v1 and the GPS location (longitude, latitude) of v2 is greater than a certain small positive distance"""
    return 2 * 6371.0 * asin(sqrt((sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > 0.0001

