from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 have the same carid"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is immediately subsequent to the grpid of v1"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v3 is immediately subsequent to the grpid of v2"""
    return var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v3 is later than the timestamp of v2"""
    return var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed time from v1 to v3 is positive"""
    return var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 0.0) and ((var_bindings["v2"]["speed"] > 0.0) and (var_bindings["v3"]["speed"] > 0.0))

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are not significantly different"""
    return (abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 10.0) and ((abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 10.0) and (abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 10.0))

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic bearings from the position in v1 to the position in v2 and from the position in v2 to the position in v3 are within a small angular range of each other"""
    return abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 540) % 360) - 180) <= 30.0

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the position recorded in v2 is within a certain spatial tolerance of the point obtained by interpolating along the geographic path from the position in v1 to the position in v3 at the fraction given by the elapsed time from v1 to v2 divided by the elapsed time from v1 to v3"""
    return pow(var_bindings["v2"]["latitude"] - (var_bindings["v1"]["latitude"] + (var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]))), 2) + pow(var_bindings["v2"]["longitude"] - (var_bindings["v1"]["longitude"] + (var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]))), 2) <= 1e-06

