from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is 2 to 4 contexts after v1, i.e., the grpid of v2 differs from the grpid of v1 by an integer from 2 to 4"""
    return (var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and (var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 is earlier than the timestamp of v2 with a positive elapsed time within a certain short interval"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_2)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 belongs to the same taxi as v1"""
    return var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v3 lies strictly between the grpids of v1 and v2"""
    return (var_bindings["v3"]["grpid"] > min(var_bindings["v1"]["grpid"], var_bindings["v2"]["grpid"])) and (var_bindings["v3"]["grpid"] < max(var_bindings["v1"]["grpid"], var_bindings["v2"]["grpid"]))

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v3 is sufficiently high"""
    return var_bindings["v3"]["speed"] > _N_THRESHOLD_2

