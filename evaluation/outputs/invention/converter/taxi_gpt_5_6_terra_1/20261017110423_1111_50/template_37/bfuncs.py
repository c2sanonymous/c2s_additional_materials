from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The two contexts belong to the same taxi, the grpid of v2 is exactly two greater than the grpid of v1, the timestamp of v2 is later than the timestamp of v1, both recorded speeds are sufficiently high, and the geographic displacement between their recorded positions is sufficiently substantial."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_1) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_1) and (2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) >= _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the geographic bearing from the position in v1 to the position in v2 and the circular mean direction of the directions recorded in v1 and v2 does not exceed a reasonable directional-consistency tolerance."""
    return abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"])))) + 180) % 360 - 180) <= _N_THRESHOLD_3

