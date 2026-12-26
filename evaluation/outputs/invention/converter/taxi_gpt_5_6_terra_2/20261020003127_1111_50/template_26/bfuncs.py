from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid and v2.carid are different"""
    return var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.timestamp and v2.timestamp are within the same sufficiently short time period"""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance from the position recorded in v1 to the position recorded in v2 is sufficiently large for the initial geodesic bearing from v1 to v2 to be reliable"""
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) >= _N_THRESHOLD_2

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed and v2.speed are both sufficiently high"""
    return (var_bindings["v1"]["speed"] >= _N_THRESHOLD_3) and (var_bindings["v2"]["speed"] >= _N_THRESHOLD_3)

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed is sufficiently higher than v2.speed"""
    return var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"] >= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the circular absolute difference between the initial geodesic bearing from v1's position to v2's position and v1.direction is within a small heading tolerance, and the circular absolute difference between that bearing and v2.direction is within the same small heading tolerance"""
    return (abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v1"]["direction"] + 180) % 360) - 180) <= _N_THRESHOLD_5) and (abs(((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - var_bindings["v2"]["direction"] + 180) % 360) - 180) <= _N_THRESHOLD_5)

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the positions recorded in v1 and v2 divided by v1.speed minus v2.speed is no less than a configured minimum safe closing-time headway"""
    return (6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2)))) / (var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) >= _N_THRESHOLD_6

