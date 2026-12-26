from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid is not equal to v2.carid"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is within a certain small time threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 50.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 50.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between v1.direction and the bearing angle calculated from v1's GPS location to v2's GPS location is within a certain angular tolerance"""
    return (abs(var_bindings["v1"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))) <= 30.0) or (abs(360 - abs(var_bindings["v1"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))))) <= 30.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between v2.direction and the bearing angle calculated from v2's GPS location to v1's GPS location is within a certain angular tolerance"""
    return (abs(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]))))) <= 30.0) or (abs(360 - abs(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))))) <= 30.0)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the locations reported in v1 and v2 is larger than a head-on separation threshold, where that threshold is larger when the higher of the speeds reported in v1 and v2 is higher"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > 0.02 + 0.001 * max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

