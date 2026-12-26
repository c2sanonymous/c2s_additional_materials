from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 differs from the grpid of v1 by an integer from 2 to 4, the timestamp of v1 is earlier than the timestamp of v2 with a positive elapsed time within a certain short interval, the speeds recorded in v1 and v2 are both sufficiently high, and the GPS locations of v1 and v2 are distinct"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_2) and (((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"])))))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 belongs to the same taxi as v1 and v2, the grpid of v3 lies strictly between the grpids of v1 and v2, and the speed recorded in v3 is sufficiently high"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and ((var_bindings["v3"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v3"]["grpid"] > var_bindings["v1"]["grpid"]) and ((var_bindings["v3"]["grpid"] < var_bindings["v2"]["grpid"]) and (var_bindings["v3"]["speed"] > _N_THRESHOLD_4))))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between the direction recorded in v3 and the bearing computed from the GPS location of v1 to the GPS location of v2 does not exceed a certain angular bound"""
    return min(abs(var_bindings["v3"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v3"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_5

