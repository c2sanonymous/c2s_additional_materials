from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, the grpid of v2 is greater than the grpid of v1 by an integer from 2 to 4, the timestamp of v1 is earlier than the timestamp of v2 with a positive elapsed time within a certain short interval, the speeds recorded in v1 and v2 are both sufficiently high, and the GPS locations of v1 and v2 are distinct"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] >= var_bindings["v1"]["grpid"] + 2) and ((var_bindings["v2"]["grpid"] <= var_bindings["v1"]["grpid"] + 4) and ((var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] > _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_2) and (((var_bindings["v1"]["latitude"] != var_bindings["v2"]["latitude"]) or (var_bindings["v1"]["longitude"] != var_bindings["v2"]["longitude"])))))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 belongs to the same taxi as v1 and v2, and the grpid of v3 lies strictly between the grpids of v1 and v2"""
    return (var_bindings["v3"]["carid"] == var_bindings["v1"]["carid"]) and ((var_bindings["v3"]["grpid"] > var_bindings["v1"]["grpid"]) and (var_bindings["v3"]["grpid"] < var_bindings["v2"]["grpid"]))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the perpendicular distance from the GPS location of v3 to the straight line segment joining the GPS locations of v1 and v2 does not exceed a certain small corridor bound"""
    return abs(cos(radians(var_bindings["v1"]["latitude"])) * ((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * (var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) - (var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * (var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]))) / sqrt(pow((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians(var_bindings["v1"]["latitude"])), 2) + pow(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"], 2)) <= _N_THRESHOLD_3

