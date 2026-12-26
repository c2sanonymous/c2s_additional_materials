from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same vehicle (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the consecutive record of v1 for that vehicle (v2.grpid = v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference v2.timestamp - v1.timestamp is less than a certain small time duration"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] < 5.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v2.direction is greater than a certain high reversal threshold close to 180 degrees"""
    return 180 - abs(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) - 180) > 170.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is below a certain low-speed threshold or v2.speed is below a certain low-speed threshold"""
    return (var_bindings["v1"]["speed"] < 5.0) or (var_bindings["v2"]["speed"] < 5.0)

