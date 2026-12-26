from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 is 2 to 4 contexts after v1 (i.e., their grpid values differ by an integer from 2 to 4), and v1's timestamp is earlier than v2's timestamp with a positive elapsed time within a certain short interval"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v2 are both sufficiently low"""
    return (var_bindings["v1"]["speed"] <= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_2)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations of v1 and v2 does not exceed a certain small distance bound"""
    return (6371.0 * 2 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))))) <= _N_THRESHOLD_3

