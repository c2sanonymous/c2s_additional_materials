from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid, v2.grpid equals v1.grpid plus 3, v2.timestamp is greater than v1.timestamp, v2.timestamp minus v1.timestamp is within a certain short time window, and v1.speed and v2.speed are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 3) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The product of the average of v1.speed and v2.speed and the circular absolute difference between v1.direction and v2.direction, converted to radians and divided by v2.timestamp minus v1.timestamp, does not exceed a certain physically plausible upper bound for taxi lateral acceleration, allowing tolerance for speed and direction measurement error"""
    return (((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (1000 / 3600) * radians(min(abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"])))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3

