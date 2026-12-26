from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 equals the timestamp of v2"""
    return var_bindings["v1"]["timestamp"] == var_bindings["v2"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the longitude of v1 equals the longitude of v2"""
    return var_bindings["v1"]["longitude"] == var_bindings["v2"]["longitude"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the latitude of v1 equals the latitude of v2"""
    return var_bindings["v1"]["latitude"] == var_bindings["v2"]["latitude"]

