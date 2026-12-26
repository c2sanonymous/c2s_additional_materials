from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of that vehicle"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time interval between the timestamps of v1 and v2 is within a certain range (not smaller than a certain minimum threshold and not larger than a certain maximum threshold)"""
    return (abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= 1.0) and (abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 120.0)

