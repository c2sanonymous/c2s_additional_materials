from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 is the immediately following context of v1 (their grpid values differ by 1), the elapsed time from the timestamp of v1 to the timestamp of v2 is positive and within a certain short interval, and the speeds recorded in v1 and v2 are both sufficiently high."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The lateral acceleration implied by the two contexts, computed as the average of the two recorded speeds multiplied by the circular absolute difference between the directions recorded in v1 and v2 and divided by the elapsed time from v1 to v2, after converting speed and angular units consistently, does not exceed a certain maximum plausible lateral acceleration bound."""
    return ((((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) / 3.6) * (radians(min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]))) <= _N_THRESHOLD_3

