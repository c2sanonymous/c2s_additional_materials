from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 is sufficiently high (above a certain speed threshold)"""
    return var_bindings["v1"]["speed"] > 10.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the time difference between v1.timestamp and v2.timestamp (v2.timestamp minus v1.timestamp) is positive and sufficiently small (within a certain upper bound)"""
    return ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0)) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the reported direction in v1 and the bearing angle calculated from v1's longitude and latitude to v2's longitude and latitude does not exceed a certain angular threshold"""
    return min(abs(var_bindings["v1"]["direction"] - (degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) + 360) % 360), 360 - abs(var_bindings["v1"]["direction"] - (degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) + 360) % 360)) <= 45.0

