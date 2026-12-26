from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid of v1 equals the carid of v2, identifying v1 and v2 as contexts from the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid of v2 is exactly one greater than the grpid of v1, identifying v2 as the context consecutive to v1 in that taxi's context sequence."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in both v1 and v2 are sufficiently high."""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the directions recorded in v1 and v2 is within a small tolerance."""
    return min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic displacement computed from the longitudes and latitudes of v1 and v2 is not significantly lower than the distance reasonably expected from their recorded speeds and the timestamp difference between v1 and v2."""
    return 6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) >= _N_THRESHOLD_3 * ((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60))

