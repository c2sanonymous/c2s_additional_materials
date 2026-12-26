from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and (var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"])

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 has the immediately subsequent grpid after v1"""
    return var_bindings["v2"]["grpid"] - var_bindings["v1"]["grpid"] == 1

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 has the immediately subsequent grpid after v2"""
    return var_bindings["v3"]["grpid"] - var_bindings["v2"]["grpid"] == 1

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2 occurs after v1 in time and v3 occurs after v2 in time"""
    return (var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v3"]["timestamp"] > var_bindings["v2"]["timestamp"])

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are sufficiently greater than zero"""
    return (var_bindings["v1"]["speed"] > 0.0) and ((var_bindings["v2"]["speed"] > 0.0) and (var_bindings["v3"]["speed"] > 0.0))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, and v3 are not significantly different"""
    return (abs(var_bindings["v1"]["speed"] - var_bindings["v2"]["speed"]) <= 10.0) and ((abs(var_bindings["v2"]["speed"] - var_bindings["v3"]["speed"]) <= 10.0) and (abs(var_bindings["v1"]["speed"] - var_bindings["v3"]["speed"]) <= 10.0))

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic bearings from the position in v1 to the position in v2 and from the position in v2 to the position in v3 are within a small angular range of each other"""
    return abs((degrees(atan2(sin(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v2"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v2"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"])))) - degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v2"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"])))) + 180) % 360 - 180) <= 15.0

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the haversine distance from the position in v1 to the position in v3 is within a certain tolerance of the sum of the haversine distances from v1 to v2 and from v2 to v3"""
    return abs((2 * 6371.0 * asin(sqrt(pow(sin(radians((var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))) - ((2 * 6371.0 * asin(sqrt(pow(sin(radians((var_bindings["v2"]["latitude"] - var_bindings["v1"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin(radians((var_bindings["v2"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), 2)))) + (2 * 6371.0 * asin(sqrt(pow(sin(radians((var_bindings["v3"]["latitude"] - var_bindings["v2"]["latitude"]) / 2)), 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin(radians((var_bindings["v3"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), 2)))))) <= 0.1

