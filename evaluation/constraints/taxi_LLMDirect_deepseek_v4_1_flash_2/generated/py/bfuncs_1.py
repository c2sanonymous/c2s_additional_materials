from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are contexts of the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next context of that taxi immediately after v1 (v2.grpid = v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain high-speed threshold"""
    return (var_bindings["v1"]["speed"] > 60.0) and (var_bindings["v2"]["speed"] > 60.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference between v1.direction and v2.direction (the smaller angle between the two bearing values, in [0, 180] degrees) does not exceed a certain angular threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 45.0

