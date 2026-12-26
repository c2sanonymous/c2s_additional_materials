from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, identifying them as contexts of the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus one, identifying v2 as the consecutive context after v1 within that taxi's context sequence."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in both v1 and v2 are sufficiently high."""
    return min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) >= _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between the speeds recorded in v1 and v2 is not substantial."""
    return abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= _N_THRESHOLD_2

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The circular absolute difference between the directions recorded in v1 and v2 is sufficiently small."""
    return min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_3

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the longitude-latitude positions in v1 and v2 is not less than a conservative minimum distance derived from v2.timestamp minus v1.timestamp and the speeds recorded in v1 and v2, allowing tolerance for GPS-position error and short transient changes in motion."""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) >= (min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) - _N_THRESHOLD_4

