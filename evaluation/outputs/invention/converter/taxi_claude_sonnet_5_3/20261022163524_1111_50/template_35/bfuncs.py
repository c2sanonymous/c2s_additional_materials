from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 equals the carid recorded in v2, the grpid recorded in v2 minus the grpid recorded in v1 is between 2 and 4 inclusive, the speed recorded in v1 is significantly greater than zero, the speed recorded in v2 is significantly greater than zero, and the circular angular difference between the direction recorded in v1 and the direction recorded in v2 is sufficiently small"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= 4) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_1) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference between the direction recorded in v2 and the bearing computed from the longitude and latitude recorded in v1 and the longitude and latitude recorded in v2 does not exceed a certain tolerance that is allowed to grow with the grpid difference between v2 and v1"""
    return degrees(acos(cos(radians(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))))))) <= _N_THRESHOLD_3

