from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 equals the carid of v2, and the grpid of v2 exceeds the grpid of v1 by at least 2 and at most 4"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and (var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 exceeds a certain sufficiently low threshold indicating the vehicle is in motion, and the speed recorded in v2 exceeds that same threshold"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain small threshold indicating a consistent heading across the span"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates of v1 and v2 exceeds a certain minimum displacement threshold sufficient to compute a reliable initial bearing"""
    return 2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) > _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the initial bearing from the geographic position of v1 to the geographic position of v2 and the direction recorded in v1 does not exceed a certain moderate upper bound, and the minimum angular difference between that same initial bearing and the direction recorded in v2 does not exceed a certain moderate upper bound"""
    return (min(abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])))) + 360) % 360 - var_bindings["v1"]["direction"]), 360 - abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])))) + 360) % 360 - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_4) and (min(abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])))) + 360) % 360 - var_bindings["v2"]["direction"]), 360 - abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])))) + 360) % 360 - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_4)

