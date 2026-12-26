from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 belong to four different vehicles"""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v4"]["carid"]) and ((var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["carid"] != var_bindings["v4"]["carid"]) and (var_bindings["v3"]["carid"] != var_bindings["v4"]["carid"])))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2, v3, and v4 are each within the same short time period as v1"""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1) and ((abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v1"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic locations of v2, v3, and v4 are each within a certain local traffic range of the geographic location of v1"""
    return (6371 * 2 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2) and ((6371 * 2 * asin(sqrt(pow(sin(radians((var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2) and (6371 * 2 * asin(sqrt(pow(sin(radians((var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin(radians((var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2))) <= _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, v3, and v4 are all sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_3) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_3) and ((var_bindings["v3"]["speed"] >= _N_THRESHOLD_3) and (var_bindings["v4"]["speed"] >= _N_THRESHOLD_3)))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the directions recorded in v2, v3, and v4 are pairwise within a small circular angular tolerance"""
    return (min(abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_4) and ((min(abs(var_bindings["v2"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v2"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_4) and (min(abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v3"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_4))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic bearing from the position of v1 to each of v2, v3, and v4 is within a reasonable angular tolerance of either the common peer direction or the direction opposite to the common peer direction"""
    return (abs(cos(radians(var_bindings["v2"]["direction"] - degrees(atan2((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos((radians(var_bindings["v1"]["latitude"]) + radians(var_bindings["v2"]["latitude"])) / 2), var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]))))) >= _N_THRESHOLD_5) and ((abs(cos(radians(var_bindings["v2"]["direction"] - degrees(atan2((var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) * cos((radians(var_bindings["v1"]["latitude"]) + radians(var_bindings["v3"]["latitude"])) / 2), var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]))))) >= _N_THRESHOLD_5) and (abs(cos(radians(var_bindings["v2"]["direction"] - degrees(atan2((var_bindings["v4"]["longitude"] - var_bindings["v1"]["longitude"]) * cos((radians(var_bindings["v1"]["latitude"]) + radians(var_bindings["v4"]["latitude"])) / 2), var_bindings["v4"]["latitude"] - var_bindings["v1"]["latitude"]))))) >= _N_THRESHOLD_5))

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 is within a reasonable circular angular tolerance of each of the directions recorded in v2, v3, and v4"""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_6) and ((min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_6) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_6))

