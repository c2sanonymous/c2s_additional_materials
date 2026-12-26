from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different vehicles"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are within the same short time period"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speeds of both v1 and v2 are sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """assuming each taxi continues at the speed and direction recorded in its context, their extrapolated trajectories have a closest approach at a time within a short future prediction horizon"""
    return (((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians(var_bindings["v1"]["latitude"])) * ((var_bindings["v2"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v1"]["direction"])))) + (var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540 * ((var_bindings["v2"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v1"]["direction"]))))) < 0) and (0 - ((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians(var_bindings["v1"]["latitude"])) * ((var_bindings["v2"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v1"]["direction"])))) + (var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540 * ((var_bindings["v2"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v1"]["direction"]))))) <= _N_THRESHOLD_3 * (pow((var_bindings["v2"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v1"]["direction"]))), 2) + pow((var_bindings["v2"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v1"]["direction"]))), 2)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """assuming each taxi continues at the speed and direction recorded in its context, the minimum geographic distance between their extrapolated positions during the short future prediction horizon is less than a minimum safe projected separation distance"""
    return sqrt(pow((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians(var_bindings["v1"]["latitude"])), 2) + pow((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540, 2) - pow((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * 111320 * cos(radians(var_bindings["v1"]["latitude"])) * ((var_bindings["v2"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v1"]["direction"])))) + (var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 110540 * ((var_bindings["v2"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v1"]["direction"])))), 2) / (pow((var_bindings["v2"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * sin(radians(var_bindings["v1"]["direction"]))), 2) + pow((var_bindings["v2"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v2"]["direction"]))) - (var_bindings["v1"]["speed"] * 1000 / 3600 * cos(radians(var_bindings["v1"]["direction"]))), 2))) < _N_THRESHOLD_4

