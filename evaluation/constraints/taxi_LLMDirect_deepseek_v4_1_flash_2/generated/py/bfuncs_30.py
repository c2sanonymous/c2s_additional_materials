from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 have the same carid."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1 and v2.timestamp > v1.timestamp."""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"])

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed and v2.speed are both above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 5.0) and (var_bindings["v2"]["speed"] > 5.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction that is halfway between v1.direction and v2.direction along the smaller angular arc is within a certain angular threshold of the bearing from the GPS position of v1 to the GPS position of v2."""
    return min(abs(degrees(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"])))) - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))))), 360 - abs(degrees(atan2(sin(radians(var_bindings["v1"]["direction"])) + sin(radians(var_bindings["v2"]["direction"])), cos(radians(var_bindings["v1"]["direction"])) + cos(radians(var_bindings["v2"]["direction"])))) - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))))) <= 45.0

