from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi and are consecutive records of that taxi (v1.carid = v2.carid and v2.grpid = v1.grpid + 1)"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is above a certain high-speed threshold"""
    return var_bindings["v1"]["speed"] > 80.0

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is below a certain near-zero speed threshold"""
    return var_bindings["v2"]["speed"] < 5.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is greater than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS positions recorded in v1 and v2 is greater than zero"""
    return (var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"])

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v1.direction and the azimuth from the GPS position of v1 to the GPS position of v2 does not exceed a certain moderate angular threshold"""
    return degrees(acos(cos(radians(var_bindings["v1"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))))))) <= 90.0

