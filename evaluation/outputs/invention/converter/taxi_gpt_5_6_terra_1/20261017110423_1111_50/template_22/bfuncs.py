from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, v3, and v4 belong to four different vehicles."""
    return (var_bindings["v1"]["carid"] != var_bindings["v2"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v3"]["carid"]) and ((var_bindings["v1"]["carid"] != var_bindings["v4"]["carid"]) and ((var_bindings["v2"]["carid"] != var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["carid"] != var_bindings["v4"]["carid"]) and (var_bindings["v3"]["carid"] != var_bindings["v4"]["carid"])))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v2, v3, and v4 are each within the same short time period as v1."""
    return (abs(var_bindings["v1"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= _N_THRESHOLD_1) and ((abs(var_bindings["v1"]["timestamp"] - var_bindings["v3"]["timestamp"]) <= _N_THRESHOLD_1) and (abs(var_bindings["v1"]["timestamp"] - var_bindings["v4"]["timestamp"]) <= _N_THRESHOLD_1))

def bfunc_3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The geographic location of each of v2, v3, and v4 is within a certain local traffic range of the geographic location of v1."""
    return (2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v2"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v2"]["latitude"])) * pow(sin((radians(var_bindings["v2"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_2) and ((2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v3"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v3"]["latitude"])) * pow(sin((radians(var_bindings["v3"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_2) and (2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings["v4"]["latitude"]) - radians(var_bindings["v1"]["latitude"])) / 2), 2) + cos(radians(var_bindings["v1"]["latitude"])) * cos(radians(var_bindings["v4"]["latitude"])) * pow(sin((radians(var_bindings["v4"]["longitude"]) - radians(var_bindings["v1"]["longitude"])) / 2), 2))) <= _N_THRESHOLD_2))

def bfunc_4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The smallest circular angular difference between the direction of v1 and the direction of each of v2, v3, and v4 is within a small tolerance."""
    return (min(abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v2"]["direction"])) <= _N_THRESHOLD_3) and ((min(abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v3"]["direction"])) <= _N_THRESHOLD_3) and (min(abs(var_bindings["v1"]["direction"] - var_bindings["v4"]["direction"]), 360 - abs(var_bindings["v1"]["direction"] - var_bindings["v4"]["direction"])) <= _N_THRESHOLD_3))

def bfunc_5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speeds of v2, v3, and v4 are all sufficiently low."""
    return (var_bindings["v2"]["speed"] <= _N_THRESHOLD_4) and ((var_bindings["v3"]["speed"] <= _N_THRESHOLD_4) and (var_bindings["v4"]["speed"] <= _N_THRESHOLD_4))

def bfunc_6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """The speed of v1 is not significantly higher than the average speed of v2, v3, and v4."""
    return var_bindings["v1"]["speed"] - ((var_bindings["v2"]["speed"] + var_bindings["v3"]["speed"] + var_bindings["v4"]["speed"]) / 3) <= _N_THRESHOLD_5

