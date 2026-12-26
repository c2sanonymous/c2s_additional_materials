from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 all have the same carid (belong to the same taxi)."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1 and v3.grpid = v2.grpid + 1, i.e., the three contexts are consecutive records of that taxi."""
    return (var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1) and (var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.timestamp < v2.timestamp and v2.timestamp < v3.timestamp."""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed, v2.speed, and v3.speed are all above a certain moving-speed threshold."""
    return (var_bindings["v1"]["speed"] > 10.0) and ((var_bindings["v2"]["speed"] > 10.0) and (var_bindings["v3"]["speed"] > 10.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The signed angular change from the azimuth of the segment from v1's GPS position (longitude, latitude) to v2's GPS position (longitude, latitude) to the azimuth of the segment from v2's GPS position to v3's GPS position, normalized to (-180, 180] degrees, has magnitude greater than a certain small turn-discrimination threshold."""
    return abs(degrees(atan2(sin(radians(degrees(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"])) - degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])))), cos(radians(degrees(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"])) - degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]))))))) > 5.0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The signed angular change from v1.direction to v3.direction, normalized to (-180, 180] degrees, has magnitude greater than the same small turn-discrimination threshold as in bfunc5."""
    return abs(degrees(atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v1"]["direction"]))))) > 5.0

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The signed angular change described in bfunc5 and the signed angular change described in bfunc6 have the same sign, i.e., the turning direction indicated by the reported heading sequence is not opposite to the turning direction indicated by the GPS trajectory."""
    return ((degrees(atan2(sin(radians(degrees(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"])) - degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])))), cos(radians(degrees(atan2(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"], var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"])) - degrees(atan2(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"], var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]))))))) * (degrees(atan2(sin(radians(var_bindings["v3"]["direction"] - var_bindings["v1"]["direction"])), cos(radians(var_bindings["v3"]["direction"] - var_bindings["v1"]["direction"])))))) > 0

