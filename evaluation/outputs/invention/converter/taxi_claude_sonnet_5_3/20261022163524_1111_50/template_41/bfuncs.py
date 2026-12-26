from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 all belong to the same taxi, the grpid of v2 equals the grpid of v1 plus one, and the grpid of v3 equals the grpid of v2 plus one"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the acceleration computed from v1 to v2 (speed of v2 minus speed of v1, divided by the timestamp difference between v2 and v1) and the acceleration computed from v2 to v3 (speed of v3 minus speed of v2, divided by the timestamp difference between v3 and v2) does not exceed a certain upper bound representative of the maximum plausible jerk over two consecutive sampling intervals"""
    return abs(((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) * (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) - ((var_bindings["v3"]["speed"] - var_bindings["v2"]["speed"]) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) * (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= _N_THRESHOLD_1

