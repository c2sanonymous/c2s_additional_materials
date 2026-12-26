from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is exactly five greater than the grpid of v1, the timestamp of v2 is later than the timestamp of v1, the elapsed time between their timestamps is within a moderate reporting window, and both recorded speeds are sufficiently high"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 5) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_2)))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic displacement between the recorded positions of v1 and v2 is not significantly lower than a conservative distance expected from the average of their recorded speeds multiplied by their elapsed time, with units converted consistently"""
    return 2 * 6371 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) >= _N_THRESHOLD_3 * (((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) * (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) / 3600)

