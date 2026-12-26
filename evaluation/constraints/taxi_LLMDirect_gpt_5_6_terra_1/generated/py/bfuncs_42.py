from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 is consecutive to v2"""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1, v2, and v3 are strictly increasing in that order"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v2"]["speed"] >= 30.0) and (var_bindings["v3"]["speed"] >= 30.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distances from v1 to v2 and from v2 to v3 are both sufficiently substantial"""
    return (sqrt(pow(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"], 2) + pow(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], 2)) >= 0.0001) and (sqrt(pow(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"], 2) + pow(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], 2)) >= 0.0001)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the signed circular change in reported direction from v1 to v2 and the signed circular change between the geographic bearing from v1 to v2 and the geographic bearing from v2 to v3 is within a certain tolerance"""
    return abs(degrees(atan2(sin(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])))) - degrees(atan2(sin(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) - atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])), cos(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) - atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]))))) <= 45.0

