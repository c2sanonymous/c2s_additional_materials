from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid recorded in v1 equals the carid recorded in v2."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in v2 is exactly one greater than the grpid recorded in v1."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in v1 and v2 are both sufficiently high."""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The square root of the sum of: (1) the squared longitudinal acceleration, computed as the speed difference between v2 and v1 divided by the timestamp difference between v2 and v1, and (2) the squared turning-related acceleration, computed as the average of their speeds multiplied by the smallest circular angular difference between their directions, converted to radians, divided by the timestamp difference between v2 and v1, does not exceed a physically reasonable total-acceleration upper bound."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (sqrt(pow((((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) * 1000 / 3600) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2) + pow((((((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * 1000 / 3600) * radians(min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2)) <= _N_THRESHOLD_2)

