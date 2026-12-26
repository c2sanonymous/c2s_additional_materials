from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.carid, v2.carid, and v3.carid are equal"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2.grpid = v1.grpid + 1 and v3.grpid = v2.grpid + 1"""
    return (var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.timestamp < v2.timestamp and v2.timestamp < v3.timestamp"""
    return (var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and (var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"])

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1.speed, v2.speed, and v3.speed are all above a certain moving-speed threshold"""
    return (var_bindings["v1"]["speed"] > 0.0) and ((var_bindings["v2"]["speed"] > 0.0) and (var_bindings["v3"]["speed"] > 0.0))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance between the GPS positions (longitude, latitude) of v1 and v3 is greater than zero"""
    return 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) > 0

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the sum of the haversine distances between the GPS positions (longitude, latitude) of v1 and v2 and between the GPS positions of v2 and v3, divided by the haversine distance between the GPS positions of v1 and v3, does not exceed a certain maximum path-detour factor"""
    return (6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) + 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)))) / 6371.0 * 2 * asin(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))) <= 2.0

