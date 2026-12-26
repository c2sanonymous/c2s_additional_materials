from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 have the same carid"""
    return var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid + 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.grpid equals v2.grpid + 1"""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.timestamp is greater than v2.timestamp"""
    return var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v2.timestamp and v1.timestamp is sufficiently small"""
    return var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v3.timestamp and v2.timestamp is sufficiently small"""
    return var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 60.0

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the positions recorded in v1 and v2 is positive"""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) > 0.001

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the positions recorded in v2 and v3 is positive"""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2))))) > 0.001

def bfunc_11(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is sufficiently high"""
    return var_bindings["v2"]["speed"] >= 40.0

def bfunc_12(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute angular difference between the bearing from v1 to v2 and the bearing from v2 to v3 does not exceed a speed-dependent threshold that is smaller when v2.speed is higher"""
    return (180 - abs(abs(degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]))))) - 180)) <= (100.0 - 0.6 * var_bindings["v2"]["speed"])

