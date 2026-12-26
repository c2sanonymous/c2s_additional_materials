from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts for that taxi (v2.grpid = v1.grpid + 1)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain minimum speed threshold."""
    return var_bindings["v1"]["speed"] > 1.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is above the same minimum speed threshold."""
    return var_bindings["v2"]["speed"] > 1.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The lateral acceleration proxy, defined as the product of the arithmetic mean of v1.speed and v2.speed and the smaller angle between v1.direction and v2.direction divided by (v2.timestamp - v1.timestamp), does not exceed a certain maximum lateral acceleration threshold."""
    return (((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (180 - abs(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) - 180))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 1000.0

