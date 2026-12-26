from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid)."""
    return var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1 (v2 is the next sequential context of v1)."""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp > v1.timestamp."""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain high-speed threshold."""
    return (var_bindings["v1"]["speed"] > 60.0) and (var_bindings["v2"]["speed"] > 60.0)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the smaller angular difference between v2.direction and the azimuth from the GPS position of v1 to the GPS position of v2 does not exceed a certain angular threshold."""
    return degrees(acos(cos(radians(var_bindings["v2"]["direction"] - degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))))))) <= 60.0

