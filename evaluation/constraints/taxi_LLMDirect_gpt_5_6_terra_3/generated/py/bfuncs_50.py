from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the group number of v2 is exactly one greater than the group number of v1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the group number of v3 is exactly one greater than the group number of v2"""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1, v2, and v3 are strictly increasing"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both timestamp intervals from v1 to v2 and from v2 to v3 are sufficiently short"""
    return (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 30.0) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 30.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speeds in v1 and v3 are within a certain narrow range"""
    return abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 10.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS-derived average speeds from v1 to v2 and from v2 to v3 are within a certain narrow range"""
    return abs(((6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60))) - ((6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2))))) / ((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) / (60 * 60)))) <= 15.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded directions in v1, v2, and v3 are mutually within a certain angular tolerance"""
    return (abs((var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"] + 180) % 360 - 180) <= 45.0) and ((abs((var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"] + 180) % 360 - 180) <= 45.0) and (abs((var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"] + 180) % 360 - 180) <= 45.0))

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the recorded speed in v2 is within a certain range of both the recorded speed in v1 and the recorded speed in v3"""
    return (abs(var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) <= 15.0) and (abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 15.0)

