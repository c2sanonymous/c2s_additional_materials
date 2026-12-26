from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid equals v2.carid)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 180.0)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 occurs later than v1 (v2.timestamp > v1.timestamp) and the time gap v2.timestamp - v1.timestamp is less than a certain small duration"""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute rate of speed change between v1 and v2, |(v2.speed - v1.speed) / (v2.timestamp - v1.timestamp)|, does not exceed a certain maximum plausible acceleration rate"""
    return abs((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) <= 10.0

