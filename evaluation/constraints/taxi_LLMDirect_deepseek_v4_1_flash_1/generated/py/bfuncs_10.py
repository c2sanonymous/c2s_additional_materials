from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi (their carid fields are equal)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v1"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1 and v3.grpid equals v2.grpid + 1, so v1, v2, and v3 are consecutive records of that taxi in order."""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and v3.timestamp is greater than v2.timestamp."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The duration between v2.timestamp and v1.timestamp is sufficiently small, and the duration between v3.timestamp and v2.timestamp is sufficiently small."""
    return (abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 6.0) and (abs(var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 6.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between the signed circular angular change from v1.direction to v2.direction divided by (v2.timestamp - v1.timestamp) and the signed circular angular change from v2.direction to v3.direction divided by (v3.timestamp - v2.timestamp) does not exceed a certain threshold."""
    return abs((degrees(atan2(sin(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - (degrees(atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]))) <= 0.0

