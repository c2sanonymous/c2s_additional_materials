from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (i.e., carid of v1 equals carid of v2)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 is earlier than the timestamp of v2"""
    return var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp difference between v1 and v2 is sufficiently large"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) > _N_THRESHOLD_1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the direction recorded in v1 and the direction recorded in v2 divided by the timestamp difference between v1 and v2 does not exceed a certain upper bound"""
    return implies((var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]), (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1))

