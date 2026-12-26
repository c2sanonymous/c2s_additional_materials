from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, v2.grpid equals v1.grpid plus 2, v2.timestamp is greater than v1.timestamp, v2.timestamp minus v1.timestamp is within a sufficiently short duration, the speeds in v1 and v2 are both sufficiently high and do not differ substantially, and the circular absolute difference between v1.direction and v2.direction is sufficiently small"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_3) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_1) and ((abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= _N_THRESHOLD_2) and (min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) <= _N_THRESHOLD_4)))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the longitude-latitude positions recorded in v1 and v2 is greater than a configured tolerance for nearly unchanged GPS positions"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) > _N_THRESHOLD_5

