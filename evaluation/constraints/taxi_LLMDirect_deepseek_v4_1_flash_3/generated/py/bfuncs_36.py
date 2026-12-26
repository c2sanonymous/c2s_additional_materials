from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid, v2.carid, and v3.carid are pairwise different"""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and (var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.timestamp and v3.timestamp are each within a certain small time tolerance of v1.timestamp"""
    return (abs(var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 1.0) and (abs(var_bindings["v3"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 1.0)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the location (longitude, latitude) reported in v1 and the location reported in v2 is below a certain small spatial radius"""
    return 6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= 0.1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the location (longitude, latitude) reported in v1 and the location reported in v3 is below a certain small spatial radius"""
    return 6371.0 * 2 * asin(sqrt(pow(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2), 2))) <= 0.1

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speed reported in v1 does not exceed a certain congestion-appropriate speed threshold"""
    return var_bindings["v1"]["speed"] <= 30.0

