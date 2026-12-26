from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is the same as the carid recorded in v3"""
    return var_bindings["v1"]["carid"] == var_bindings["v3"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v2 is the same as the carid recorded in v4"""
    return var_bindings["v2"]["carid"] == var_bindings["v4"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the carid recorded in v1 is different from the carid recorded in v2"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid recorded in v3 immediately follows the grpid recorded in v1"""
    return var_bindings["v3"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the grpid recorded in v4 immediately follows the grpid recorded in v2"""
    return var_bindings["v4"]["grpid"] - var_bindings["v2"]["grpid"] == 1

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamp recorded in v1 is sufficiently close to the timestamp recorded in v2"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the position (longitude and latitude) recorded in v1 is spatially close to the position recorded in v2"""
    return 2 * 6371 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) <= _N_THRESHOLD_2

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 is sufficiently close to the direction recorded in v2"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_3

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the spatial distance between the position recorded in v3 and the position recorded in v4 is sufficiently close to the spatial distance between the position recorded in v1 and the position recorded in v2"""
    return abs((2 * 6371 * atan2(sqrt(pow(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2), 2))))) - (2 * 6371 * atan2(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)), sqrt(1 - (pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))))) <= _N_THRESHOLD_4

