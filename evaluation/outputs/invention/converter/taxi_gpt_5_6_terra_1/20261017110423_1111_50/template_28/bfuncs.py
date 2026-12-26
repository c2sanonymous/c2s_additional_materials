from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The three contexts have pairwise different carid values."""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and (var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The timestamps of the three contexts lie within the same short time period."""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1) and ((abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v2"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic distance between every pair of the three recorded positions is within a local traffic range."""
    return (2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2) and ((2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v1"]["latitude"] - var_bindings["v3"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2) and (2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v3"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v3"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the recorded directions of every pair of the three contexts is within a small tolerance."""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360, 360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360)) <= _N_THRESHOLD_3) and ((min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]) % 360, 360 - (abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]) % 360)) <= _N_THRESHOLD_3) and (min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]) % 360, 360 - (abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]) % 360)) <= _N_THRESHOLD_3))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds recorded in all three contexts are sufficiently high."""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_4) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_4) and (var_bindings["v3"]["speed"] >= _N_THRESHOLD_4))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The difference between the greatest and smallest recorded speeds among the three contexts does not exceed a small traffic-flow consistency tolerance."""
    return max(max(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]), var_bindings["v3"]["speed"]) - min(min(var_bindings["v1"]["speed"], var_bindings["v2"]["speed"]), var_bindings["v3"]["speed"]) <= _N_THRESHOLD_5

