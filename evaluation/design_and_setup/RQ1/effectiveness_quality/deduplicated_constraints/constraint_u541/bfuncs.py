from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid, meaning v1 and v2 belong to the same taxi."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1, meaning v2 is the immediate next context recorded for that taxi."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain high-speed threshold."""
    return var_bindings["v1"]["speed"] > 80.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is above the same high-speed threshold."""
    return var_bindings["v2"]["speed"] > 80.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp - v1.timestamp is positive."""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp - v1.timestamp is not larger than a certain maximum high-speed sampling interval threshold."""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0

