from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is consecutive to v1 in the context sequence of their taxi"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v2 is later than the timestamp recorded in v1"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the elapsed time between the timestamps recorded in v1 and v2 is sufficiently short"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently high"""
    return var_bindings["v1"]["speed"] >= 40.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the location recorded in v2 and the location projected from v1 using the speed and direction recorded in v1 over the elapsed time between v1 and v2 is within a certain tolerance"""
    return 6371 * sqrt(pow(radians(var_bindings["v2"]["latitude"] - (var_bindings["v1"]["latitude"] + degrees((var_bindings["v1"]["speed"] * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) / 6371) * cos(radians(var_bindings["v1"]["direction"]))))), 2) + pow(cos(radians(var_bindings["v1"]["latitude"])) * radians(var_bindings["v2"]["longitude"] - (var_bindings["v1"]["longitude"] + degrees(((var_bindings["v1"]["speed"] * ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) / 6371) * sin(radians(var_bindings["v1"]["direction"]))) / cos(radians(var_bindings["v1"]["latitude"]))))), 2)) <= 0.4

