from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 and v3 is consecutive to v2"""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v1 is earlier than the timestamp recorded in v2, and the timestamp recorded in v2 is earlier than the timestamp recorded in v3"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v2"]["speed"] >= 30.0) and (var_bindings["v3"]["speed"] >= 30.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the contexts provide valid positive elapsed times from v1 to v2 and from v2 to v3"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] > 0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the signed circular direction change from v1 to v2 divided by the elapsed time from v1 to v2 and the signed circular direction change from v2 to v3 divided by the elapsed time from v2 to v3 is within a certain upper bound"""
    return abs(((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) + 180) % 360) - 180) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) - ((((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]) + 180) % 360) - 180) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"])) <= 45.0

