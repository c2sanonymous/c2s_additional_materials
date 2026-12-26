from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi: v1.carid = v2.carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the record immediately following v1 in that taxi's sequence: v2.grpid = v1.grpid + 1"""
    return var_bindings["v2"]["grpid"] == (var_bindings["v1"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference v2.timestamp - v1.timestamp is positive"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference v2.timestamp - v1.timestamp does not exceed a certain maximum expected inter-context interval"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 180.0

