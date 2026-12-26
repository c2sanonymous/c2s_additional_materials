from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid (belong to the same taxi)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1 (v1 and v2 are consecutive recorded contexts of the same taxi)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between v1.direction and v2.direction is greater than a certain sharp-turn angular threshold."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) > 45.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The arithmetic mean of v1.speed and v2.speed is below a certain maximum speed threshold that is safe for such a sharp turn."""
    return (var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2 < 80.0

