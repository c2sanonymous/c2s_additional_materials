from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 have the same carid, v2.grpid equals v1.grpid plus one, and v3.grpid equals v2.grpid plus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp, v3.timestamp is greater than v2.timestamp, and v3.timestamp minus v1.timestamp is within a certain short collection window"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v3"]["speed"] > _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the signed circular heading-change rate from v1.direction to v2.direction and the signed circular heading-change rate from v2.direction to v3.direction, divided by the temporal separation between the midpoints of the intervals from v1 to v2 and from v2 to v3, does not exceed a certain physically plausible upper bound for taxi yaw acceleration, allowing tolerance for direction-measurement noise"""
    return abs((atan2(sin(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) / ((var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 2)) <= _N_THRESHOLD_3

