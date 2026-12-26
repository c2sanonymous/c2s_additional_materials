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
    return var_bindings["v1"]["speed"] >= 40.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 40.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction reported in v1 and the direction reported in v2 is within a certain small angular tolerance"""
    return (180.0 - abs(180.0 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))) <= 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction reported in v1 and the bearing angle calculated from the GPS location reported in v1 to the GPS location reported in v2 is close to a right angle"""
    return abs(180.0 - abs(180.0 - abs(var_bindings["v1"]["direction"] - degrees(atan2((sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"]))), (cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))))) - 90.0) <= 10.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction reported in v2 and the bearing angle calculated from the GPS location reported in v1 to the GPS location reported in v2 is close to a right angle"""
    return abs(180.0 - abs(180.0 - abs(var_bindings["v2"]["direction"] - degrees(atan2((sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"]))), (cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))))) - 90.0) <= 10.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the longitude and latitude reported in v1 and the longitude and latitude reported in v2 is larger than a certain lateral separation threshold, where that threshold is larger when the higher of the speed reported in v1 and the speed reported in v2 is higher"""
    return (2 * 6371.0 * asin(sqrt(((sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))))) > 0.005 + 5e-05 * max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

