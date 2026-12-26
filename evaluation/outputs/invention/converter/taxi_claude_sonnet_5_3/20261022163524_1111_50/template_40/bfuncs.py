from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 minus the grpid of v1 is between 2 and 4 inclusive, and the speeds recorded in both v1 and v2 are significantly high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= 4) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the longitude and latitude recorded in v1 and the longitude and latitude recorded in v2 is significantly greater than zero"""
    return 6371 * (2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > _N_THRESHOLD_2

