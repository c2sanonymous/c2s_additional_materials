from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different taxis (v1.carid is not equal to v2.carid)."""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between v1.timestamp and v2.timestamp is less than a certain small time tolerance."""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the GPS positions (longitude, latitude) recorded in v1 and v2 is less than a certain spatial proximity threshold."""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) <= 0.1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Both v1.speed and v2.speed are above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between v1.direction and v2.direction does not exceed a certain flow-alignment threshold."""
    return min((abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360), (360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360))) <= 45.0

