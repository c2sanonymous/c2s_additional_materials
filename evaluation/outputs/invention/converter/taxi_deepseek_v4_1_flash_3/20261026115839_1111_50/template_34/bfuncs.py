from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi (v1.carid = v2.carid), v2 is non-consecutive after v1 (v2.grpid - v1.grpid >= 2), v2.timestamp - v1.timestamp is positive and within a certain time window, v1.speed is sufficiently high, v2.speed is sufficiently high, and the smaller angular difference between v1.direction and v2.direction modulo 360 degrees is sufficiently large"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] >= 2) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] > 0) and ((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1) and ((var_bindings["v1"]["speed"] >= _N_THRESHOLD_2) and ((var_bindings["v2"]["speed"] >= _N_THRESHOLD_3) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360, 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]) % 360) >= _N_THRESHOLD_4))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the straight-line distance between v1's position (computed from v1.longitude and v1.latitude) and v2's position (computed from v2.longitude and v2.latitude) divided by v2.timestamp - v1.timestamp does not exceed a certain upper bound that is sufficiently lower than the average of v1.speed and v2.speed"""
    return sqrt(pow((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) * cos(radians((var_bindings["v1"]["latitude"] + var_bindings["v2"]["latitude"]) / 2)) * 111.32, 2) + pow((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) * 111.32, 2)) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= (((var_bindings["v1"]["speed"] + var_bindings["v2"]["speed"]) / 2) / 3600) * _N_THRESHOLD_5

