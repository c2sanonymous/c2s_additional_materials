from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 have pairwise different carid (they belong to three different taxis)."""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and (var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 are pairwise within the same time period (the timestamp difference between any pair among them does not exceed a certain value)."""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1) and ((abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v2"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the distance between any two of v1, v2, and v3 does not exceed a certain value."""
    return (pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v2"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v2"]["longitude"]), 2) <= _N_THRESHOLD_2) and ((pow(abs(var_bindings["v1"]["latitude"] - var_bindings["v3"]["latitude"]), 2) + pow(abs(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"]), 2) <= _N_THRESHOLD_2) and (pow(abs(var_bindings["v2"]["latitude"] - var_bindings["v3"]["latitude"]), 2) + pow(abs(var_bindings["v2"]["longitude"] - var_bindings["v3"]["longitude"]), 2) <= _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute angular difference between the directions of any two of v1, v2, and v3 does not exceed a certain small value."""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_3) and ((min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_3) and (min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_3))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the instantaneous speeds of at least one pair among v1, v2, and v3 exceeds a certain value (i.e., the maximum pairwise speed difference exceeds a threshold)."""
    return (abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) > _N_THRESHOLD_4) or ((abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) > _N_THRESHOLD_4) or (abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) > _N_THRESHOLD_4))

