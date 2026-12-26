from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the group number of v2 is exactly one greater than that of v1, and the group number of v3 is exactly one greater than that of v2"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps are strictly increasing from v1 to v2 to v3"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both timestamp intervals from v1 to v2 and from v2 to v3 are sufficiently short"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 30.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speeds in v1, v2, and v3 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= 40.0) and ((var_bindings["v2"]["speed"] >= 40.0) and (var_bindings["v3"]["speed"] >= 40.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the signed circular direction changes from v1 to v2 and from v2 to v3 have the same rotational sign"""
    return ((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) * (((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 540) % 360) - 180)) > 0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both signed circular direction changes from v1 to v2 and from v2 to v3 are nonzero"""
    return (abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) > 0) and (abs(((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 540) % 360) - 180) > 0)

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the sum of the absolute circular direction changes from v1 to v2 and from v2 to v3 does not exceed a certain maximum plausible cumulative turning angle"""
    return abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 540) % 360) - 180) + abs(((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 540) % 360) - 180) <= 90.0

