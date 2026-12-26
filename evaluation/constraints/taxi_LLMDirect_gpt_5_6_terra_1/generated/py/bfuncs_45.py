from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 within that taxi's context sequence"""
    return abs(var_bindings["v1"]["grpid"] - var_bindings["v2"]["grpid"]) == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 is consecutive to v2 within that taxi's context sequence"""
    return abs(var_bindings["v2"]["grpid"] - var_bindings["v3"]["grpid"]) == 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1, v2, and v3 are strictly increasing, with v2 occurring between v1 and v3"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed times from v1 to v2 and from v2 to v3 are sufficiently similar and sufficiently short, and the speeds recorded in v1 and v3 are sufficiently high and sufficiently similar"""
    return (abs((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= 20.0) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 45.0) and (((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 45.0) and ((var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v3"]["speed"] >= 30.0) and (abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 15.0)))))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v2 is within a certain tolerance of the arithmetic mean of the speeds recorded in v1 and v3"""
    return abs(var_bindings["v2"]["speed"] - ((var_bindings["v1"]["speed"] + var_bindings["v3"]["speed"]) / 2)) <= 20.0

