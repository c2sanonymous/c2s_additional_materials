from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is greater than the grpid of v1 by an integer from 2 to 4, and the timestamp of v2 is later than the timestamp of v1 with a positive elapsed time"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average elapsed time per context between v1 and v2, computed as the elapsed time divided by the difference in their grpid values, lies within a certain plausible sampling-interval range (not smaller than a certain minimum positive interval and not larger than a certain maximum interval)"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) >= _N_THRESHOLD_1) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) <= _N_THRESHOLD_2)

