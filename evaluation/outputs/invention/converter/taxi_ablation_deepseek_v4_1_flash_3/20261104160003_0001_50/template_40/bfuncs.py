from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, and the grpid of v2 differs from the grpid of v1 by an integer from 2 to 4"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] <= 4))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp of v1 is earlier than the timestamp of v2, and the elapsed time from v1 to v2 is positive and within a certain short interval"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_3)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently low and the speed recorded in v2 is sufficiently high"""
    return (var_bindings["v1"]["speed"] <= _N_THRESHOLD_1) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 is sufficiently high and the speed recorded in v2 is sufficiently low"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] <= _N_THRESHOLD_1)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the average speed computed from the haversine distance between the GPS locations of v1 and v2 divided by the elapsed time from v1 to v2, after converting distance and time units consistently, is not less than the smaller of the two recorded speeds by more than a certain tolerance and does not exceed the larger of the two recorded speeds by more than a certain tolerance"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) >= min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) - _N_THRESHOLD_4) and ((6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) <= max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]) + _N_THRESHOLD_4))

