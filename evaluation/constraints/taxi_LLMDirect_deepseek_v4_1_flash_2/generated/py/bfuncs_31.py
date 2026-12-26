from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid (belong to the same taxi)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1 (v1 and v2 are consecutive records of the same taxi)"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain high-speed threshold"""
    return var_bindings["v1"]["speed"] > 60.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is below a certain near-zero speed threshold"""
    return var_bindings["v2"]["speed"] < 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS positions (longitude, latitude) recorded in v1 and v2 is greater than a certain minimum displacement threshold"""
    return (6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > 0.005

