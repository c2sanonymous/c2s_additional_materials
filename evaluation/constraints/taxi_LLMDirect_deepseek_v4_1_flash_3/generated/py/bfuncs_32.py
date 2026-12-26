from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2.timestamp and v1.timestamp is positive and sufficiently small"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 2.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 50.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS location reported in v2 and the location obtained by moving from the GPS location reported in v1 at the speed reported in v1 in the direction reported in v1 for the duration equal to v2.timestamp minus v1.timestamp does not exceed a certain distance threshold"""
    return (sqrt(pow(((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * 6371.0) - (((var_bindings["v1"]["speed"] * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) / 3600.0) * sin(radians(var_bindings["v1"]["direction"]))), 2.0) + pow(((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) * 6371.0) - (((var_bindings["v1"]["speed"] * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) / 3600.0) * cos(radians(var_bindings["v1"]["direction"]))), 2.0)) <= 0.05)

