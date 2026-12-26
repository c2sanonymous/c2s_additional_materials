from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle (v1.carid equals v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate next record of v1 for that vehicle (v2.grpid equals v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the duration between v2.timestamp and v1.timestamp is sufficiently small"""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 15.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 40.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the position recorded in v2 and the position predicted by projecting from the position recorded in v1 along the direction recorded in v1 at the speed recorded in v1 for the duration between v2.timestamp and v1.timestamp does not exceed a certain threshold that increases with the duration"""
    return sqrt(pow((((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2)) * 111.32) - ((var_bindings["v1"]["speed"] * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600) * sin(radians(var_bindings["v1"]["direction"])))), 2) + pow((((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 111.32) - ((var_bindings["v1"]["speed"] * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600) * cos(radians(var_bindings["v1"]["direction"])))), 2)) <= 0.019 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])

