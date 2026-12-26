from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive contexts of the same taxi, i.e., v1.carid = v2.carid and v2.grpid = v1.grpid + 1"""
    return ((var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"])) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain speed threshold"""
    return ((var_bindings["v1"]["speed"] > 35.0)) and ((var_bindings["v2"]["speed"] > 35.0))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the GPS positions of v1 and v2 are distinct"""
    return ((var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"])) or ((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the angular difference between v1.direction and the azimuth from v1's GPS location to v2's GPS location does not exceed a certain angular threshold"""
    return min(abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= 90.0

