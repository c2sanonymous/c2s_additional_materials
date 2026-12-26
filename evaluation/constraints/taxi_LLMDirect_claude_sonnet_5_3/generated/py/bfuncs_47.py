from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same vehicle"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 are consecutive records of that vehicle in sequence"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 0.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 0.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v1 and v2 is sufficiently large"""
    return 6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) >= 1.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v2 and v3 is sufficiently large"""
    return 6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2), 2)))) >= 1.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the direction in v2 and the bearing computed from v1 to v2 does not exceed a certain threshold"""
    return min(abs(var_bindings["v2"]["direction"] - (degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360), 360 - abs(var_bindings["v2"]["direction"] - (degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)) <= 100.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the direction in v2 and the bearing computed from v2 to v3 does not exceed a certain threshold"""
    return min(abs(var_bindings["v2"]["direction"] - (degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360), 360 - abs(var_bindings["v2"]["direction"] - (degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360)) <= 100.0

