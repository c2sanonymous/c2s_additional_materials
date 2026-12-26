from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has the immediately subsequent grpid after v1"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 is later than the timestamp of v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently small"""
    return var_bindings["v1"]["speed"] <= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is sufficiently greater than zero"""
    return var_bindings["v2"]["speed"] > 0.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed time between the timestamps of v1 and v2 is positive"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the positions recorded in v1 and v2 is sufficiently greater than zero"""
    return (6371.0 * 2 * atan2(sqrt((sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) > 0.001

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smallest absolute angular difference between the geographic bearing from the position in v1 to the position in v2 and the direction recorded in v2, accounting for wraparound at 360 degrees, is within a certain acceptable range"""
    return degrees(acos(cos(radians(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v2"]["direction"])))) <= 45.0

