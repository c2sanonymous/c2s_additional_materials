from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The contexts have equal carid values, v2.grpid equals v1.grpid plus two, v2.timestamp is later than v1.timestamp by a sufficiently short interval, both speeds are nonnegative, and both directions are in the range from 0 degrees inclusive to 360 degrees exclusive."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= 0) and ((var_bindings["v2"]["speed"] >= 0) and ((var_bindings["v1"]["direction"] >= 0) and ((var_bindings["v1"]["direction"] < 360) and ((var_bindings["v2"]["direction"] >= 0) and (var_bindings["v2"]["direction"] < 360)))))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The magnitude of the difference between the velocity vectors computed from v1 and v2 does not exceed a plausible upper bound on acceleration magnitude multiplied by the elapsed time. Convert speeds from kilometers per hour to meters per second, interpret directions clockwise from true north, and use seconds for elapsed time and meters per second squared for acceleration."""
    return sqrt(pow((var_bindings["v2"]["speed"] / 3.6 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] / 3.6 * sin(radians(var_bindings["v1"]["direction"]))), 2) + pow((var_bindings["v2"]["speed"] / 3.6 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] / 3.6 * cos(radians(var_bindings["v1"]["direction"]))), 2)) <= _N_THRESHOLD_2 * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])

