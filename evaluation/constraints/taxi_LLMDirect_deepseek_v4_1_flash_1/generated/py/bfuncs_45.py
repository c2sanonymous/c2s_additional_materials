from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 belong to the same taxi (their carid fields are equal)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v3"]["carid"] == var_bindings["v4"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 are consecutive records of that taxi: v2.grpid = v1.grpid + 1, v3.grpid = v2.grpid + 1, and v4.grpid = v3.grpid + 1."""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and (var_bindings["v4"]["grpid"] == var_bindings["v3"]["grpid"] + 1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps are strictly increasing: v2.timestamp > v1.timestamp, v3.timestamp > v2.timestamp, and v4.timestamp > v3.timestamp."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v4"]["timestamp"] > var_bindings["v3"]["timestamp"]))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The durations between v1 and v2, between v2 and v3, and between v3 and v4 are all sufficiently small."""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 61.0) and ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 61.0) and (var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"] <= 61.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Both v2.speed and v3.speed are sufficiently high."""
    return (var_bindings["v2"]["speed"] >= 50.0) and (var_bindings["v3"]["speed"] >= 50.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The absolute difference between the rate of change of the signed turn rate from the first interval to the second interval and the rate of change of the signed turn rate from the second interval to the third interval does not exceed a certain threshold, where the signed turn rate of an interval is the signed circular angular difference between the directions at the interval endpoints divided by the interval duration."""
    return abs((atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) - atan2(sin(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (atan2(sin(radians(var_bindings["v4"]["direction"] - var_bindings["v3"]["direction"])), cos(radians(var_bindings["v4"]["direction"] - var_bindings["v3"]["direction"]))) / (var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) - atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / (var_bindings["v4"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= 0.1

