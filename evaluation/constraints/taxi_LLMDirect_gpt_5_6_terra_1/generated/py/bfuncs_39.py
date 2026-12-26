from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 and v3 is consecutive to v2"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps are strictly increasing from v1 to v2 to v3"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are sufficiently high and mutually similar"""
    return (var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v2"]["speed"] >= 30.0) and ((var_bindings["v3"]["speed"] >= 30.0) and ((abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 20.0) and ((abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 20.0) and (abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 20.0)))))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular differences between the directions recorded in v1, v2, and v3 are sufficiently small"""
    return (abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360) - 180) <= 45.0) and ((abs(((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 180) % 360) - 180) <= 45.0) and (abs(((var_bindings["v3"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360) - 180) <= 45.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic location recorded in v2 is within a certain tolerance of the timestamp-weighted interpolated location between the geographic locations recorded in v1 and v3"""
    return sqrt(pow(var_bindings["v2"]["latitude"] - (var_bindings["v1"]["latitude"] + ((var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]))), 2) + pow(var_bindings["v2"]["longitude"] - (var_bindings["v1"]["longitude"] + ((var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]))), 2)) <= 0.0015

