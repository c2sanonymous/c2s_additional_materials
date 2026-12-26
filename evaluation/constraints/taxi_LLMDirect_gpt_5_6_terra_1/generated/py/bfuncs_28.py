from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamps of v1 and v2 is within a certain short time range"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 5.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic locations recorded in v1 and v2 are sufficiently close"""
    return pow(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"], 2) + pow(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"], 2) <= 0.0001

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in both v1 and v2 are sufficiently high"""
    return ((var_bindings["v1"]["speed"] >= 40.0)) and ((var_bindings["v2"]["speed"] >= 40.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speeds recorded in v1 and v2 is within a certain small range"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 20.0

