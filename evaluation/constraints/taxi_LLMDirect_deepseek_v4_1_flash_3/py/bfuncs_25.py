from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is within a certain small time threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 60.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently low"""
    return var_bindings["v2"]["speed"] <= 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the bearing from the GPS location reported in v1 to the GPS location reported in v2 is within a certain angular tolerance of the direction reported in v1"""
    return abs((degrees(atan2((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2)), var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) - var_bindings["v1"]["direction"] + 540) % 360 - 180) <= 30.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations reported in v1 and v2 is larger than a certain safe following distance"""
    return 6371.0 * 2 * atan2(sqrt((sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))), sqrt(1 - ((sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + (cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) > 0.05

