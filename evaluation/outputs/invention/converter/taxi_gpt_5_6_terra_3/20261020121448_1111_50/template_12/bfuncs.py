from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and v2's grpid is exactly one greater than v1's grpid."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2's timestamp is later than v1's by a sufficiently short interval."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The haversine distance between the positions recorded in v1 and v2 is sufficiently large."""
    return 2 * 6371 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) >= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in both v1 and v2 are sufficiently high."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_3)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller circular difference between the directions recorded in v1 and v2 is sufficiently small."""
    return abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 360) % 360) - 180) >= 180 - _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The initial bearing from v1's position to v2's position is defined."""
    return not (((((var_bindings["v1"]["latitude"] == var_bindings["v2"]["latitude"]) and (((((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"] + 360) % 360) == 0) or (abs(var_bindings["v1"]["latitude"]) == 90))))) or (((var_bindings["v1"]["latitude"] == -var_bindings["v2"]["latitude"]) and (((((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"] + 360) % 360) == 180) or (abs(var_bindings["v1"]["latitude"]) == 90)))))))

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller circular difference between the initial bearing from v1's position to v2's position and each of the directions recorded in v1 and v2 is within a certain tolerance."""
    return (abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_5) and (abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v2"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_5)

