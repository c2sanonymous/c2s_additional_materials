from math import *
from typing import Any

def bfunc_0(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid is not equal to v2.carid (v1 and v2 belong to different vehicles)"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between v1.timestamp and v2.timestamp is within a certain small time threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 0.5

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 40.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 40.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction reported in v1 and the direction reported in v2 is in an oblique range: it is not close to parallel (0 degrees), not close to antiparallel (180 degrees), and not close to a right angle (90 degrees)"""
    return ((180 - abs(180 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) > 20.0)) and (((180 - abs(180 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) < 180 - 20.0)) and ((abs((180 - abs(180 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))) - 90) > 20.0)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS location (longitude and latitude) reported in v1 and the GPS location (longitude and latitude) reported in v2 is larger than a certain oblique-crossing separation threshold, and this threshold is larger when the higher of v1.speed and v2.speed is higher"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > 0.02 + 0.0005 * max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

