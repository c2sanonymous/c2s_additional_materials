from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, and the grpid of v2 exceeds the grpid of v1 by an amount within a certain bounded range, and the circular difference between the direction of v1 and the direction of v2 is sufficiently close to one hundred eighty degrees"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= _N_THRESHOLD_1) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= _N_THRESHOLD_2) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) >= _N_THRESHOLD_3)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is not sufficiently high"""
    return var_bindings["v2"]["speed"] <= _N_THRESHOLD_4

