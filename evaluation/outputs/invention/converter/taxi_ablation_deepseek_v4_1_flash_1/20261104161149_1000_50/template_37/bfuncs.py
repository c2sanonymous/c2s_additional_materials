from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 immediately follows v1 in that taxi's sequence (their grpid values differ by exactly 1), and the timestamp difference from v1 to v2 is positive and within a certain short time range."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference, accounting for circular wrap-around, between the direction recorded in v1 and the direction recorded in v2 does not exceed a certain small upper bound."""
    return min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_2

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance computed from the latitude and longitude of v1 and v2 is sufficiently large."""
    return (6371 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) >= _N_THRESHOLD_3

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """at least one of the speeds recorded in v1 and v2 is sufficiently high."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_4) or (var_bindings["v2"]["speed"] >= _N_THRESHOLD_4)

