from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid recorded in v1 equals the carid recorded in v2."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The grpid recorded in v2 is exactly one greater than the grpid recorded in v1."""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic displacement computed from the longitude and latitude recorded in v1 and v2, divided by the timestamp difference between v2 and v1, does not exceed the greater of the speeds recorded in v1 and v2 by more than a physically reasonable allowance for acceleration and positioning uncertainty."""
    return 6371.0 * 2 * sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)) <= max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) + _N_THRESHOLD_1 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])

