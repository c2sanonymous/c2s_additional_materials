from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The carid values of v1 and v2 are equal, the grpid of v2 exceeds the grpid of v1 by between two and four, the timestamp of v2 is later than the timestamp of v1, the elapsed time from v1 to v2 is within a short-to-moderate reporting window, and the speeds recorded in both v1 and v2 are sufficiently high."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the directions recorded in v1 and v2, divided by the elapsed time between their timestamps, does not exceed a physically reasonable heading-change-rate upper bound."""
    return abs((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360) - 180)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3

