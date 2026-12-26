from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next record after v1 for that taxi (v2.grpid = v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the arithmetic mean of v1.speed and v2.speed is above a certain speed threshold"""
    return ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) > 10.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the speed computed as the haversine distance between the GPS positions (longitude, latitude) of v1 and v2 divided by (v2.timestamp - v1.timestamp) and the arithmetic mean of v1.speed and v2.speed does not exceed a certain tolerance"""
    return abs((6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) - ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2)) <= 60.0

