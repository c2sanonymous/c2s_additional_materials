from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid), v2 is non-consecutive after v1 (v2.grpid - v1.grpid >= 2), and the elapsed time from v1 to v2 is positive (v2.timestamp - v1.timestamp > 0)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average time between successive contexts across the span from v1 to v2, computed as (v2.timestamp - v1.timestamp) / (v2.grpid - v1.grpid), is not less than a certain lower bound and not greater than a certain upper bound"""
    return (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) >= _N_THRESHOLD_1)) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"]) <= _N_THRESHOLD_2))

