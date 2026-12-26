from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different vehicles."""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps of v1 and v2 are within the same short time period."""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in v1 and v2 are both sufficiently high."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic distance between the locations recorded in v1 and v2 is within a certain short car-following range."""
    return 6371 * 2 * asin(sqrt(pow(sin((radians(var_bindings["v1"]["latitude"]) - radians(var_bindings["v2"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v1"]["longitude"]) - radians(var_bindings["v2"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the directions recorded in v1 and v2 is within a small tolerance."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the direction recorded in v2 and the geographic bearing from the location recorded in v2 to the location recorded in v1 is within a small angular tolerance."""
    return min(abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_5

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed recorded in v2 is not significantly higher than the speed recorded in v1."""
    return var_bindings["v2"]["speed"] <= var_bindings["v1"]["speed"] + _N_THRESHOLD_6

