from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid), v2 is non-consecutive after v1 (v2.grpid - v1.grpid >= 2), and the elapsed time v2.timestamp - v1.timestamp is positive and within a certain time window."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The straight-line distance between v1's position (computed from v1.longitude and v1.latitude) and v2's position (computed from v2.longitude and v2.latitude) divided by the elapsed time v2.timestamp - v1.timestamp is not less than the smaller of v1.speed and v2.speed minus a certain tolerance."""
    return ((6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) * 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) - _N_THRESHOLD_2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The straight-line distance between v1's position (computed from v1.longitude and v1.latitude) and v2's position (computed from v2.longitude and v2.latitude) divided by the elapsed time v2.timestamp - v1.timestamp is not greater than the larger of v1.speed and v2.speed plus a certain tolerance."""
    return ((6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) * 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) + _N_THRESHOLD_3

