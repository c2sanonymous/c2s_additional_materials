from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is exactly one greater than the grpid of v1"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp interval between v1 and v2 is sufficiently short"""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 50.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 50.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS positions in v1 and v2 is approximately equal to the distance implied by their recorded speeds over the timestamp interval, within a certain tolerance"""
    return abs((6371.0 * 2 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))) - ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600))) <= 1.0

