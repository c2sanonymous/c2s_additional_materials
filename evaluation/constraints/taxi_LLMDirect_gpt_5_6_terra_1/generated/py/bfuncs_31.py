from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v2 is later than the timestamp recorded in v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed time between the timestamps recorded in v1 and v2 is within a certain moderate short-term range"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 10.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1 and v2 report sufficiently high speeds"""
    return (var_bindings["v1"]["speed"] >= 30.0) and (var_bindings["v2"]["speed"] >= 30.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the locations recorded in v1 and v2 is sufficiently substantial"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) >= 0.1

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular difference between the geographic bearing from the location recorded in v1 to the location recorded in v2 and the circular mean of the directions recorded in v1 and v2 is within a certain range"""
    return abs(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"]))))) <= 45.0

