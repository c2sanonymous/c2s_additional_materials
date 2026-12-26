from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid of v1 differs from the carid of v2"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the timestamp of v1 and the timestamp of v2 does not exceed a certain small temporal threshold"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance computed from the geographic coordinates of v1 and v2 does not exceed a certain moderate proximity threshold"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both the speed recorded in v1 and the speed recorded in v2 exceed a certain moderate threshold"""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] > _N_THRESHOLD_3)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v1 and the initial bearing from the geographic position of v1 to the geographic position of v2 does not exceed a certain small threshold, indicating that v1 is headed toward v2 and is therefore behind v2"""
    return min(abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the minimum angular difference between the direction recorded in v2 and the initial bearing from the geographic position of v2 to the geographic position of v1 exceeds a certain large threshold, indicating that v2 is headed away from v1 and is therefore ahead of v1"""
    return min(abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v2"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"])))) + 360) % 360))) > _N_THRESHOLD_5

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed recorded in v1 does not exceed the speed recorded in v2 by more than a certain reasonable margin"""
    return var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"] <= _N_THRESHOLD_6

