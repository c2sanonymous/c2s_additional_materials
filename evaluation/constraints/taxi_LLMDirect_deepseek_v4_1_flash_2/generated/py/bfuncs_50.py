from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid is equal to v1.grpid + 2."""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and the difference v2.timestamp - v1.timestamp is less than a certain short stationary-observation duration."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] < 61.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is below a certain near-zero speed threshold."""
    return var_bindings["v1"]["speed"] < 1.5

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is below the same near-zero speed threshold."""
    return var_bindings["v2"]["speed"] < 1.5

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between v1.direction and v2.direction, measured in degrees and restricted to [0, 180], does not exceed a certain maximum stationary heading-drift threshold."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 90.0

