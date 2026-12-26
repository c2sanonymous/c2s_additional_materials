from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 exceeds the grpid of v1 by at least 2 and at most 4, both the speed recorded in v1 and the speed recorded in v2 exceed a certain sufficiently high threshold indicating sustained fast travel, the timestamp of v2 is strictly greater than the timestamp of v1, and the minimum angular difference between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain small threshold indicating a consistent heading across the span"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the haversine distance computed from the geographic coordinates of v1 and v2 to the difference between the timestamp of v2 and the timestamp of v1 is not less than a certain fraction of the minimum of the speed recorded in v1 and the speed recorded in v2"""
    return (2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) * 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= _N_THRESHOLD_3 * min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

