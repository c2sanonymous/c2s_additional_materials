from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid equals v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """(v2.timestamp - v1.timestamp) is greater than a certain positive minimum duration"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0.5

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """(v2.timestamp - v1.timestamp) is less than a certain maximum duration"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] < 200.0

