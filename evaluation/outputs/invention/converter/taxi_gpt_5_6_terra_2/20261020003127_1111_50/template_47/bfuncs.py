from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and v2.grpid equals v1.grpid plus 3."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp, and v2.timestamp minus v1.timestamp is within a sufficiently short duration relative to feasible taxi reversal behavior."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in v1 and v2 are both sufficiently high and do not differ substantially."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_2) and (abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= _N_THRESHOLD_3))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The circular absolute difference between the directions recorded in v1 and v2 is sufficiently small."""
    return min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_4

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the longitude-latitude positions recorded in v1 and v2 is greater than a configured tolerance for nearly unchanged GPS positions."""
    return 6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) > _N_THRESHOLD_5

