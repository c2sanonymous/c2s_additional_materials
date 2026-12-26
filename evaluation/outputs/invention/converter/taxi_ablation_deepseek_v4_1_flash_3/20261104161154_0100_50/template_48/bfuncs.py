from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is greater than the grpid of v1 by an integer from 2 to 4, the timestamp of v1 is earlier than the timestamp of v2, and the elapsed time from v1 to v2 is positive and within a certain short interval"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v2 are both sufficiently high, and the GPS locations of v1 and v2 are distinct"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_1) and (((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"]))))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between the directions recorded in v1 and v2 divided by the haversine distance between the GPS locations of v1 and v2, after converting angular and distance units consistently, does not exceed a certain maximum plausible turn-curvature bound"""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))))) <= _N_THRESHOLD_2

