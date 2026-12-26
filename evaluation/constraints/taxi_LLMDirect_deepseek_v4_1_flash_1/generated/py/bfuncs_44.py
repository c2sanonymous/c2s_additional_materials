from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2.grpid equals v1.grpid + 1, v2.timestamp is greater than v1.timestamp, and the duration between v2.timestamp and v1.timestamp is sufficiently small."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= 60.0)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 and v3 belong to the same taxi, v3.grpid equals v2.grpid + 1, v3.timestamp is greater than v2.timestamp, and the duration between v3.timestamp and v2.timestamp is sufficiently small."""
    return (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and ((var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"]) and (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"] <= 60.0)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.speed is sufficiently high."""
    return var_bindings["v2"]["speed"] >= 60.0

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the shortest geographic distance from the position recorded in v2 to the straight line segment connecting the position recorded in v1 and the position recorded in v3 does not exceed a certain threshold."""
    return abs((6371.0 * cos(radians(var_bindings["v1"]["latitude"])) * radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * (6371.0 * radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"])) - (6371.0 * radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"])) * (6371.0 * cos(radians(var_bindings["v1"]["latitude"])) * radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]))) / sqrt(pow(6371.0 * cos(radians(var_bindings["v1"]["latitude"])) * radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]), 2) + pow(6371.0 * radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]), 2)) <= 0.3

