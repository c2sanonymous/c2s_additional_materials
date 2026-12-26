from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 refer to the same taxi, v2 is three grpid steps after v1, and v2 has a later timestamp"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine separation of v1 and v2 divided by their elapsed time, expressed in kilometres per hour, does not exceed a certain upper bound"""
    return (2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) * 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1

