from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next context of v1 in the same vehicle's context sequence (v2.grpid = v1.grpid + 1 and v1.timestamp < v2.timestamp)"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"])

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is significantly higher than the speed recorded in v1"""
    return var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"] > _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the ratio of the absolute difference between the speeds of v2 and v1 to the difference between the timestamps of v2 and v1 does not exceed a certain upper bound"""
    return abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_2

