from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi (equal carid), the grpid of v2 equals the grpid of v1 plus one, the grpid of v3 equals the grpid of v2 plus one, the timestamp of v2 is strictly greater than the timestamp of v1, and the timestamp of v3 is strictly greater than the timestamp of v2"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 exceeds a certain sufficiently low threshold indicating the vehicle is in motion"""
    return var_bindings["v2"]["speed"] > _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v3 exceeds a certain sufficiently low threshold indicating the vehicle is in motion"""
    return var_bindings["v3"]["speed"] > _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the ratio of the minimum angular difference between the direction of v2 and the direction of v1 to the difference between the timestamp of v2 and the timestamp of v1, and the ratio of the minimum angular difference between the direction of v3 and the direction of v2 to the difference between the timestamp of v3 and the timestamp of v2, does not exceed a certain physically reasonable upper bound for the rate of change of turning rate of a taxi"""
    return abs(((180 - abs(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) - 180)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - ((180 - abs(abs(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]) - 180)) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]))) <= _N_THRESHOLD_2

