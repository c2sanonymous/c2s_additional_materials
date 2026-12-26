from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (same carid), the grpid of v2 exceeds the grpid of v1 by an amount within a bounded range, and the speed recorded in v1 and the speed recorded in v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the haversine distance between the position (longitude and latitude) recorded in v1 and the position recorded in v2 to the difference between the timestamp recorded in v2 and the timestamp recorded in v1 is not sufficiently small"""
    return (6371 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= _N_THRESHOLD_2

