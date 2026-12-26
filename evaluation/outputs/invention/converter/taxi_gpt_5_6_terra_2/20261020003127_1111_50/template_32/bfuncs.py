from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, and v2.grpid equals v1.grpid plus 3"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp, and the haversine distance between the longitude-latitude positions in v1 and v2 does not exceed a distance physically feasible for a taxi traveling at a configured maximum operational speed during v2.timestamp minus v1.timestamp, allowing a certain tolerance for GPS-position error"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_1 * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600) + _N_THRESHOLD_2)

