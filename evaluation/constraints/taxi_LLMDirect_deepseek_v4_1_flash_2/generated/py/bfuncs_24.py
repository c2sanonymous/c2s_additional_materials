from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the record two steps after v1 in that taxi's sequence (v2.grpid = v1.grpid + 2)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the time difference v2.timestamp - v1.timestamp is within a certain small positive bound."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 130.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """Both v1.speed and v2.speed are above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smaller angular difference between v1.direction and v2.direction (in degrees, in [0,180]) does not exceed a certain angular threshold."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 180.0

