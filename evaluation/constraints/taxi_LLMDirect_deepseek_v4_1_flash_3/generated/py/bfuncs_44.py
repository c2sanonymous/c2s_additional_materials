from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid, v2.carid, v3.carid, and v4.carid are all equal"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] == var_bindings["v3"]["carid"]) and (var_bindings["v1"]["carid"] == var_bindings["v4"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid equals v1.grpid plus 1"""
    return var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.grpid equals v2.grpid plus 1"""
    return var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v4.grpid equals v3.grpid plus 1"""
    return var_bindings["v4"]["grpid"] == var_bindings["v3"]["grpid"] + 1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp"""
    return var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3.timestamp is later than v2.timestamp"""
    return var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v4.timestamp is later than v3.timestamp"""
    return var_bindings["v4"]["timestamp"] > var_bindings["v3"]["timestamp"]

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the total elapsed time from v1.timestamp to v4.timestamp is greater than a certain stationary-check duration"""
    return var_bindings["v4"]["timestamp"] - var_bindings["v1"]["timestamp"] > 60.0

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations reported in v1 and v2 is below a certain small stationary radius"""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) <= 0.005

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations reported in v2 and v3 is below that same small stationary radius"""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2))) <= 0.005

def bfunc_11(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS locations reported in v3 and v4 is below that same small stationary radius"""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v3"]["latitude"]) / 2) + cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v3"]["longitude"]) / 2))) <= 0.005

def bfunc_12(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v2 is below a certain low-speed threshold"""
    return var_bindings["v2"]["speed"] < 5.0

def bfunc_13(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v3 is below a certain low-speed threshold"""
    return var_bindings["v3"]["speed"] < 5.0

