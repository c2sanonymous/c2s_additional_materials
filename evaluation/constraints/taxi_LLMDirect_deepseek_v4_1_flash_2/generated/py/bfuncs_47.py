from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 are consecutive records of the same taxi, i.e., v1.carid = v2.carid and v2.grpid = v1.grpid + 1."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1)

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp is later than v1.timestamp and the elapsed time v2.timestamp - v1.timestamp does not exceed a certain short-duration threshold."""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 5.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """both v1.speed and v2.speed are above a certain high-speed threshold."""
    return (var_bindings["v1"]["speed"] > 50.0) and (var_bindings["v2"]["speed"] > 50.0)

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed computed by dividing the haversine distance between the GPS positions of v1 and v2 by (v2.timestamp - v1.timestamp) is not less than a certain positive proportion of the smaller of v1.speed and v2.speed."""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) / ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / (60 * 60)) >= 0.5 * min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"])

