from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid is not equal to v2.carid."""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between v1.timestamp and v2.timestamp is within a certain small time threshold."""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 1.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed reported in v1 and the speed reported in v2 are both sufficiently high."""
    return (var_bindings["v1"]["speed"] >= 50.0) and (var_bindings["v2"]["speed"] >= 50.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute angular difference between the direction reported in v1 and the direction reported in v2 is close to a right angle, rather than being close to parallel or antiparallel."""
    return abs(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) - 90) <= 22.5

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the longitude and latitude recorded in v1 and the longitude and latitude recorded in v2 is larger than a certain crossing separation threshold, where that threshold is larger when the higher of v1.speed and v2.speed is higher."""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) > 0.02 + 0.0005 * max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

