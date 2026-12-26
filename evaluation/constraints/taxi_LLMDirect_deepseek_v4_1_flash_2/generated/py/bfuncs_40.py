from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 is the next consecutive record after v1 for that taxi (v2.grpid = v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp and the elapsed time v2.timestamp - v1.timestamp is at least a certain duration sufficient to estimate a low-speed displacement direction"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) >= 10.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain near-zero standstill threshold"""
    return (var_bindings["v1"]["speed"] > 1.0) and (var_bindings["v2"]["speed"] > 1.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are below a certain low-speed threshold"""
    return (var_bindings["v1"]["speed"] < 20.0) and (var_bindings["v2"]["speed"] < 20.0)

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and v2.direction does not exceed a certain moderate turning threshold"""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360.0 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= 30.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between the bearing from the GPS position recorded in v1 to the GPS position recorded in v2 and each of v1.direction and v2.direction does not exceed a certain angular threshold"""
    return (abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v1"]["direction"] + 540.0) % 360.0 - 180.0) <= 30.0) and (abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v2"]["direction"] + 540.0) % 360.0 - 180.0) <= 30.0)

