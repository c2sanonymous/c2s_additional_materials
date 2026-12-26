from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid equals v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the consecutive record after v1 for the same taxi (v2.grpid equals v1.grpid + 1)."""
    return var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The time difference between v2.timestamp and v1.timestamp is sufficiently small."""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 3.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The circular absolute angular difference between v1.direction and v2.direction is sufficiently large."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) > 45.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed does not exceed v1.speed by more than a certain threshold."""
    return (var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= 10.0

