from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v2 belong to the same taxi, v2 immediately follows v1 in that taxi's sequence (their grpid values differ by exactly 1), and the timestamp gap from v1 to v2 is positive and within a certain short time range."""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v2"]["timestamp"] > var_bindings["v1"]["timestamp"]) and (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"] <= _N_THRESHOLD_1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v3 and v4 belong to the same taxi, v4 immediately follows v3 in that taxi's sequence (their grpid values differ by exactly 1), and the timestamp gap from v3 to v4 is positive and within a certain short time range."""
    return (var_bindings["v3"]["carid"] == var_bindings["v4"]["carid"]) and ((var_bindings["v4"]["grpid"] == var_bindings["v3"]["grpid"] + 1) and ((var_bindings["v4"]["timestamp"] > var_bindings["v3"]["timestamp"]) and (var_bindings["v4"]["timestamp"] - var_bindings["v3"]["timestamp"] <= _N_THRESHOLD_2)))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1 and v3 belong to different taxis."""
    return var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v1 and v3 are within a certain very short time interval."""
    return abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_3

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the timestamps of v2 and v4 are within a certain very short time interval."""
    return abs(var_bindings["v2"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= _N_THRESHOLD_4

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance computed from the latitude and longitude of v1 and v3 is greater than a certain very small minimum separation."""
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)))) > _N_THRESHOLD_5

def bfunc_7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the speeds recorded in v1, v2, v3, and v4 are all sufficiently high."""
    return (var_bindings["v1"]["speed"] > _N_THRESHOLD_6) and ((var_bindings["v2"]["speed"] > _N_THRESHOLD_6) and ((var_bindings["v3"]["speed"] > _N_THRESHOLD_6) and (var_bindings["v4"]["speed"] > _N_THRESHOLD_6)))

def bfunc_8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 is approximately equal to the bearing computed from the latitude and longitude of v3 to the latitude and longitude of v1 within a certain small angular tolerance accounting for circular wrap-around."""
    return min(abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v1"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"])) * cos(radians(var_bindings["v1"]["latitude"])), cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v1"]["latitude"])) - sin(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v1"]["longitude"] - var_bindings["v3"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_7

def bfunc_9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v3 is approximately equal to the bearing computed from the latitude and longitude of v1 to the latitude and longitude of v3 within a certain small angular tolerance accounting for circular wrap-around."""
    return min(abs(var_bindings["v3"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360)), 360 - abs(var_bindings["v3"]["direction"] - ((degrees(atan2(sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])) * cos(radians(var_bindings["v3"]["latitude"])), cos(radians(var_bindings["v1"]["latitude"])) * sin(radians(var_bindings["v3"]["latitude"])) - sin(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * cos(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"])))) + 360) % 360))) <= _N_THRESHOLD_8

def bfunc_10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance computed from the latitude and longitude of v2 and v4 is greater than the geographic distance computed from the latitude and longitude of v1 and v3 by at least a certain positive lower bound."""
    return (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v2"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) * sin(radians(var_bindings["v4"]["latitude"] - var_bindings["v2"]["latitude"]) / 2) + cos(radians(var_bindings["v2"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v2"]["longitude"]) / 2) * sin(radians(var_bindings["v4"]["longitude"] - var_bindings["v2"]["longitude"]) / 2))))) - (6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2)), sqrt(1 - (sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) * sin(radians(var_bindings["v3"]["latitude"] - var_bindings["v1"]["latitude"]) / 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2) * sin(radians(var_bindings["v3"]["longitude"] - var_bindings["v1"]["longitude"]) / 2))))) >= _N_THRESHOLD_9

