from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 equals the carid of v2"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 equals the grpid of v1 plus one"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum of the speed recorded in v1 and the speed recorded in v2 exceeds a certain moderate threshold"""
    return min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) > _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the haversine distance computed from the geographic coordinates of v1 and v2 to the difference between the timestamp of v2 and the timestamp of v1 is not less than a certain fraction of the minimum of the speed recorded in v1 and the speed recorded in v2"""
    return 6371.0 * 2 * atan2(sqrt(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) * sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))), sqrt(1 - (sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) * sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)) * sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) * 3600 / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= _N_THRESHOLD_2 * min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

