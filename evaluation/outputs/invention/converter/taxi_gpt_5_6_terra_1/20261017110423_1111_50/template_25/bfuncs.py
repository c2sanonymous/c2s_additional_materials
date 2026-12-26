from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to different vehicles"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1 and v2 are within the same short time period"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1 and v2 are both sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic bearing from the position recorded in v1 to the position recorded in v2 is within a small angular tolerance of the direction recorded in v1"""
    return abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v1"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic bearing from the position recorded in v2 to the position recorded in v1 is within a small angular tolerance of the direction recorded in v2"""
    return abs(((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))) - var_bindings["v2"]["direction"] + 540) % 360) - 180) <= _N_THRESHOLD_3

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the positions recorded in v1 and v2 is not less than a minimum safe separation distance for mutually approaching taxis"""
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) >= _N_THRESHOLD_4

