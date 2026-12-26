from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2.grpid = v1.grpid + 1, i.e., they are consecutive records of the same taxi."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference v2.timestamp - v1.timestamp is positive and no larger than a certain small time value."""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 20.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are below a certain near-zero speed threshold."""
    return (var_bindings["v1"]["speed"] < 1.0) and (var_bindings["v2"]["speed"] < 1.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v2.direction does not exceed a certain small angular threshold."""
    return (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) <= 1.0) or (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) >= 360 - 1.0)

