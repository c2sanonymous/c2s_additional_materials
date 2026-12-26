from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid is at least 2 greater than v1.grpid."""
    return var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed and v2.speed are both above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Every intermediate context v3 of the same taxi with v1.grpid < v3.grpid < v2.grpid also has v3.speed above that same moving-speed threshold."""
    return ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2)) and (((var_bindings["v1"]["speed"] > 5.0)) and ((var_bindings["v2"]["speed"] > 5.0)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The time difference v2.timestamp - v1.timestamp is no greater than a certain maximum straight-driving duration."""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 10.0) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between v1.direction and v2.direction is no greater than a certain near-straight angular threshold."""
    return abs((((var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"] + 180.0) % 360.0) - 180.0)) <= 5.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between the average GPS-derived speed from v1 to v2, computed as the haversine distance between the GPS position (longitude, latitude) of v1 and the GPS position (longitude, latitude) of v2 divided by (v2.timestamp - v1.timestamp), and the arithmetic mean of v1.speed and v2.speed does not exceed a certain tolerance."""
    return abs(((6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600.0)) - ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2.0)) <= 10.0

