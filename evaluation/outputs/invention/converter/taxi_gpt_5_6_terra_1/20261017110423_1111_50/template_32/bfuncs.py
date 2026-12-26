from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is greater than the grpid of v1 by between two and four, and the timestamp of v2 is later than the timestamp of v1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic displacement between the locations recorded in v1 and v2 divided by the timestamp difference between v2 and v1 does not exceed a physically reasonable maximum taxi travel rate after allowing for positional measurement uncertainty"""
    return 2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_1 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) + _N_THRESHOLD_2

