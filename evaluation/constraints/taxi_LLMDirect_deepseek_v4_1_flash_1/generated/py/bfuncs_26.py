from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, i.e., v1.carid equals v2.carid."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the immediate successor context of v1 for that taxi, i.e., v2.grpid equals v1.grpid + 1."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The duration between v2.timestamp and v1.timestamp is sufficiently small, i.e., v2.timestamp - v1.timestamp is less than a certain small threshold."""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic distance between the positions recorded in v1 and v2 does not exceed v1.speed multiplied by (v2.timestamp - v1.timestamp) plus one half times a certain maximum acceleration threshold multiplied by the square of (v2.timestamp - v1.timestamp), assuming consistent units."""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) <= var_bindings["v1"]["speed"] / 3600 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) + 0.5 * 0.004 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])

