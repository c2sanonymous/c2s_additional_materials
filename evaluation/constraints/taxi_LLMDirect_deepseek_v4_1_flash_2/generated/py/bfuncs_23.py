from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)"""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid is exactly one greater than v1.grpid (v2.grpid = v1.grpid + 1)"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp (v2.timestamp > v1.timestamp)"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain moving-speed threshold"""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the total acceleration magnitude computed from v1 and v2, defined as sqrt( ((v2.speed - v1.speed)/(v2.timestamp - v1.timestamp))^2 + ( ((v1.speed + v2.speed)/2) * (angular_difference_in_radians(v1.direction, v2.direction)/(v2.timestamp - v1.timestamp)) )^2 ), with angular_difference_in_radians being the smaller angle between v1.direction and v2.direction in degrees (in [0,180]) converted to radians, does not exceed a certain maximum total acceleration threshold"""
    return sqrt(pow((var_bindings["v2"]["speed"] - var_bindings["v1"]["speed"]) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]), 2) + pow(((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (radians(180 - abs(180 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])), 2)) <= 25.0

