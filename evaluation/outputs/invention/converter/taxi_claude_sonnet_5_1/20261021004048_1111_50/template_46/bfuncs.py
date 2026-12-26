from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (same carid), the grpid of v2 equals the grpid of v1 plus one, and the timestamp of v2 is strictly greater than the timestamp of v1"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 exceeds a certain sufficiently low threshold indicating the vehicle is in motion"""
    return var_bindings["v2"]["speed"] > _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the product of the speed recorded in v2 and the ratio of the minimum angular difference between the direction recorded in v2 and the direction recorded in v1 to the difference between the timestamp of v2 and the timestamp of v1 does not exceed a certain physically reasonable upper bound representing the maximum lateral (centripetal) acceleration of a taxi during a turn"""
    return var_bindings["v2"]["speed"] * (min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= _N_THRESHOLD_2

