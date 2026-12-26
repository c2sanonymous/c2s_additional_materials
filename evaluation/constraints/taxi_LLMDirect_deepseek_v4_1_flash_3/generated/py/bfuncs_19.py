from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid, v2.grpid is equal to v1.grpid plus 1, v2.timestamp is later than v1.timestamp, and the difference v2.timestamp - v1.timestamp is sufficiently small"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 5.0)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between v1.direction and v2.direction divided by the difference v2.timestamp - v1.timestamp does not exceed a certain yaw-rate threshold"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (abs(degrees(atan2(sin(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]))))) <= 45.0 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]))

