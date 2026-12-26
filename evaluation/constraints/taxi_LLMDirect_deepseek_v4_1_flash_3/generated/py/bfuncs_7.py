from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different vehicles (v1.carid is not equal to v2.carid)."""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between v1.timestamp and v2.timestamp is within a certain small time threshold."""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 2.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the GPS location of v1 and the GPS location of v2 is within a certain small distance threshold."""
    return 2.0 * 6371.0 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= 0.1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute angular difference between v1.direction and v2.direction is within a certain small angle threshold."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360.0 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 20.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between v1.speed and v2.speed does not exceed a certain speed threshold."""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 20.0

