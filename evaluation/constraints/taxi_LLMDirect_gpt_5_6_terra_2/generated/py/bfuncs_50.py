from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, v2 has the immediately subsequent grpid after v1, and v3 has the immediately subsequent grpid after v2"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v2 occurs after the timestamp of v1 and the timestamp of v3 occurs after the timestamp of v2"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are all sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 5.0) and ((var_bindings["v2"]["speed"] > 5.0) and (var_bindings["v3"]["speed"] > 5.0))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed times from v1 to v2 and from v2 to v3 are positive"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] > 0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the signed wrapped direction change from v1 to v2 divided by the elapsed time from v1 to v2 and the signed wrapped direction change from v2 to v3 divided by the elapsed time from v2 to v3 does not exceed a certain physically plausible angular-acceleration threshold"""
    return abs((((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360 - 180) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - (((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 180) % 360 - 180) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]))) <= 90.0

