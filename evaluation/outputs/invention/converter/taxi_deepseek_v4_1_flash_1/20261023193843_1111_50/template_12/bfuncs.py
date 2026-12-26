from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v1 equals the timestamp recorded in v2"""
    return var_bindings["v1"]["timestamp"] == var_bindings["v2"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 equals the speed recorded in v2"""
    return var_bindings["v1"]["speed"] == var_bindings["v2"]["speed"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 equals the direction recorded in v2"""
    return var_bindings["v1"]["direction"] == var_bindings["v2"]["direction"]

