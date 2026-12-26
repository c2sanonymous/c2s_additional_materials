from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2's grpid is between v1's grpid plus 2 and v1's grpid plus 4, and the timestamp difference between v2 and v1 is positive and within a certain short time window."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between the direction recorded in v1 and the direction recorded in v2, divided by the timestamp difference between v2 and v1, does not exceed a certain maximum angular rate bound."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_2

