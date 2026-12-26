from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2 and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid of v2 is exactly one greater than the grpid of v1 and the grpid of v3 is exactly one greater than the grpid of v2"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 is earlier than the timestamp of v2 and the timestamp of v2 is earlier than the timestamp of v3, with both elapsed times positive and within a certain short interval"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= _N_THRESHOLD_2)))))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2 and v3 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_3) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_4) and (var_bindings["v3"]["speed"] > _N_THRESHOLD_5))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS locations of v1, v2 and v3 are pairwise distinct"""
    return (((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"]))) and ((((var_bindings["v2"]["latitude"] != var_bindings["v3"]["latitude"]) or (var_bindings["v2"]["longitude"] != var_bindings["v3"]["longitude"]))) and (((var_bindings["v1"]["latitude"] != var_bindings["v3"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v3"]["longitude"]))))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between the bearing from the GPS location of v1 to the GPS location of v2 and the bearing from the GPS location of v2 to the GPS location of v3 does not exceed a certain angular bound"""
    return min(abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - ((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360)), 360 - abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360) - ((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_6

