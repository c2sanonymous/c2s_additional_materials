from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and v2.grpid = v1.grpid + 2"""
    return ((var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"])) and ((var_bindings["v1"]["grpid"] + 2 == var_bindings["v2"]["grpid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp, the time difference v2.timestamp - v1.timestamp is positive and sufficiently small, and the speed reported in v1 and the speed reported in v2 are both sufficiently high"""
    return ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0)) and (((var_bindings["v1"]["speed"] >= 50.0)) and ((var_bindings["v2"]["speed"] >= 50.0))))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the arithmetic mean of v1.speed and v2.speed and the average speed computed by dividing the haversine distance between the location (longitude, latitude) reported in v1 and the location (longitude, latitude) reported in v2 by the time difference v2.timestamp - v1.timestamp does not exceed a certain speed threshold"""
    return abs(((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) - (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600)) <= 30.0

