from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the time difference between v2.timestamp and v1.timestamp is greater than a certain stationary-check duration"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 25.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations (longitude, latitude) reported in v1 and v2 is below a certain small stationary radius"""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) < 0.01

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the instantaneous speed reported in v2 does not exceed a certain low-speed threshold"""
    return var_bindings["v2"]["speed"] <= 5.0

