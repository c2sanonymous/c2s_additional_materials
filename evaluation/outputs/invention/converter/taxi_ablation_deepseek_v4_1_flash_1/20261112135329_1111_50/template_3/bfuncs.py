from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 immediately follows v1 in that taxi's sequence (their grpid values differ by exactly 1), the timestamp of v2 is later than that of v1 by a positive amount within a certain short time range, and the speed recorded in v1 is sufficiently high."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and (var_bindings["v1"]["speed"] > _N_THRESHOLD_2))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute circular angular difference between the direction recorded in v1 and the bearing computed from the latitude and longitude of v1 to the latitude and longitude of v2 does not exceed a certain small upper bound."""
    return abs((((var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)) + 540) % 360) - 180) <= _N_THRESHOLD_3

