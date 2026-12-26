from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid and v2.carid are different"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.carid equals v1.carid, v4.carid equals v2.carid, v3.grpid equals v1.grpid plus one, and v4.grpid equals v2.grpid plus one"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and ((var_bindings["v4"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v3"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v4"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same sufficiently short time period, and v3 and v4 are within the same sufficiently short time period"""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v3"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= _N_THRESHOLD_1)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, v3, and v4 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_2) and ((var_bindings["v3"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v4"]["speed"] >= _N_THRESHOLD_2)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the positions in v1 and v2 and the haversine distance between the positions in v3 and v4 are both within an unrealistically small physical separation"""
    return (6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= _N_THRESHOLD_3) and (6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2), 2))) <= _N_THRESHOLD_3)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute speed difference between v1 and v2 and the absolute speed difference between v3 and v4 are both sufficiently small"""
    return (abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= _N_THRESHOLD_4) and (abs(var_bindings["v3"]["speed"] - var_bindings["v4"]["speed"]) <= _N_THRESHOLD_4)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute direction difference between v1 and v2 and the circular absolute direction difference between v3 and v4 are both sufficiently small"""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_5) and (min(abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_5)

