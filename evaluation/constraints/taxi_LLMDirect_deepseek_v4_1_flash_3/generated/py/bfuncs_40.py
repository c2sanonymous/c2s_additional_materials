from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 are records from the same taxi and are consecutive in that taxi's context sequence (v2.grpid = v1.grpid + 1, v3.grpid = v2.grpid + 1, v4.grpid = v3.grpid + 1)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v3"]["carid"] == var_bindings["v4"]["carid"]) and (((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) == 1) and (((var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"]) == 1) and ((var_bindings["v4"]["grpid"] - var_bindings["v3"]["grpid"]) == 1)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps of v1, v2, v3, and v4 are strictly increasing and each consecutive timestamp difference is positive and sufficiently small."""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > 0) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 65.0) and (((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) > 0) and (((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 65.0) and (((var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) > 0) and ((var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= 65.0)))))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds reported in v1, v2, v3, and v4 are all sufficiently high."""
    return (var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v2"]["speed"] >= 30.0) and ((var_bindings["v3"]["speed"] >= 30.0) and (var_bindings["v4"]["speed"] >= 30.0)))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The vehicle's yaw-jerk magnitude computed from these four contexts is bounded: the absolute difference between the angular acceleration estimated from the directions and timestamps of v1, v2, and v3 and the angular acceleration estimated from the directions and timestamps of v2, v3, and v4, divided by the time between the centers of these two angular-acceleration intervals, does not exceed a certain maximum yaw-jerk threshold."""
    return abs(((degrees(acos(cos(radians(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) - degrees(acos(cos(radians(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] + var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) / 2)) - ((degrees(acos(cos(radians(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"])))) / (var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) - degrees(acos(cos(radians(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] + var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) / 2))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] + 2 * (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) + var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"]) / 4) <= 10.0

