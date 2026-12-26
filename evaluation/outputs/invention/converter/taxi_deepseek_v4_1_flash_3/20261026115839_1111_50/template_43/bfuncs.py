from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and v2 is the consecutive context after v1 (i.e., carid(v1) = carid(v2) and grpid(v2) = grpid(v1) + 1)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 belong to the same taxi and v3 is the consecutive context after v2 (i.e., carid(v2) = carid(v3) and grpid(v3) = grpid(v2) + 1)."""
    return (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp differences between v2 and v1 and between v3 and v2 are positive (timestamp(v2) - timestamp(v1) > 0 and timestamp(v3) - timestamp(v2) > 0)."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the average acceleration from v1 to v2 ((speed(v2) - speed(v1)) / (timestamp(v2) - timestamp(v1))) and the average acceleration from v2 to v3 ((speed(v3) - speed(v2)) / (timestamp(v3) - timestamp(v2))) does not exceed a certain upper bound."""
    return abs((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (var_bindings["v3"]["speed"] - var_bindings["v2"]["speed"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= _N_THRESHOLD_1

