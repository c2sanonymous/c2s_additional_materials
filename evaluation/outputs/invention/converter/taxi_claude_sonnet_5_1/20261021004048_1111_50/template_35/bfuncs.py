from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 equals the carid of v2, the grpid of v2 exceeds the grpid of v1 by at least 2 and at most 4, the speed recorded in v1 does not exceed a certain sufficiently low threshold indicating the vehicle is nearly stopped, and the speed recorded in v2 does not exceed a certain sufficiently low threshold indicating the vehicle is nearly stopped"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v1"]["speed"] <= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates of v1 and v2 does not exceed a certain small upper bound"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2

