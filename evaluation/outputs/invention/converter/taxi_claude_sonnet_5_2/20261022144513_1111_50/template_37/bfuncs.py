from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 exceeds the grpid of v1 by an amount within a bounded range, and the speed recorded in v1 and the speed recorded in v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + _N_THRESHOLD_1) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + _N_THRESHOLD_2) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_4))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular difference between the direction recorded in v1 and the bearing computed from the longitude and latitude recorded in v1 to the longitude and latitude recorded in v2 does not exceed a certain tolerance"""
    return min(abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_5

