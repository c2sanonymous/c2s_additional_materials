from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 belong to the same taxi"""
    return var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the group number of v2 is exactly one greater than the group number of v1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the group number of v3 is exactly one greater than the group number of v2"""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1, v2, and v3 are strictly increasing"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp interval between v1 and v2 is sufficiently short"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp interval between v2 and v3 is sufficiently short"""
    return var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 30.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine displacement between the GPS positions of v1 and v2 is sufficiently large"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) >= 0.1

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine displacement between the GPS positions of v2 and v3 is sufficiently large"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)))) >= 0.1

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the acceleration estimated from the speeds and timestamps of v1 and v2 and the acceleration estimated from the speeds and timestamps of v2 and v3 does not exceed a certain maximum plausible change in acceleration"""
    return abs((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (var_bindings["v3"]["speed"] - var_bindings["v2"]["speed"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= 5.0

