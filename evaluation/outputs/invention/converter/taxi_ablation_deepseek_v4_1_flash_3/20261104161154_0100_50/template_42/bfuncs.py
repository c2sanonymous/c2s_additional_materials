from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 differs from the grpid of v1 by an integer from 2 to 4, the timestamp of v2 is later than the timestamp of v1 with a positive elapsed time within a certain short interval, and the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 belongs to the same taxi as v1 and v2, and the grpid of v3 lies strictly between the grpids of v1 and v2"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and ((var_bindings["v3"]["grpid"] > var_bindings["v1"]["grpid"]) and (var_bindings["v3"]["grpid"] < var_bindings["v2"]["grpid"]))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v3 is not significantly lower than the smaller of the speeds recorded in v1 and v2 and is not significantly higher than the larger of the speeds recorded in v1 and v2"""
    return (var_bindings["v3"]["speed"] >= min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) - _N_THRESHOLD_3) and (var_bindings["v3"]["speed"] <= max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) + _N_THRESHOLD_4)

