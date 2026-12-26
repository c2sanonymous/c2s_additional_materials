from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid and v2.grpid equals v1.grpid plus 1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the difference between v2.timestamp and v1.timestamp is positive and sufficiently small"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 65.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speed reported in v1 and the average speed computed from the haversine distance between the location of v1 and the location of v2 divided by the difference between v2.timestamp and v1.timestamp does not exceed a certain speed threshold"""
    return abs(var_bindings["v1"]["speed"] - (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)))) <= 50.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speed reported in v2 and the average speed computed from the haversine distance between the location of v1 and the location of v2 divided by the difference between v2.timestamp and v1.timestamp does not exceed a certain speed threshold"""
    return abs(var_bindings["v2"]["speed"] - (6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)))) <= 50.0

