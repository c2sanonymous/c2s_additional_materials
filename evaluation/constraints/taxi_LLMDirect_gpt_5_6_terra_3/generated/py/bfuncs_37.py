from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi; the group number of v2 is exactly one greater than that of v1; the group number of v3 is exactly one greater than that of v2; their timestamps are strictly increasing; both timestamp intervals are sufficiently short; all three recorded speeds are sufficiently high; and the absolute circular differences between the recorded directions in v1 and v2 and between the recorded directions in v2 and v3 are both sufficiently large"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and ((var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1) and ((var_bindings["v1"]["timestamp"] < var_bindings["v2"]["timestamp"]) and ((var_bindings["v2"]["timestamp"] < var_bindings["v3"]["timestamp"]) and (((var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"]) <= 30.0) and (((var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]) <= 30.0) and ((var_bindings["v1"]["speed"] >= 30.0) and ((var_bindings["v2"]["speed"] >= 30.0) and ((var_bindings["v3"]["speed"] >= 30.0) and ((abs(((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360) - 180) >= 45.0) and (abs(((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 180) % 360) - 180) >= 45.0))))))))))))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the signed circular direction change from v1 to v2 and the signed circular direction change from v2 to v3 have the same rotational sign, meaning that both are clockwise or both are counterclockwise"""
    return (((var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"] + 180) % 360) - 180) * (((var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"] + 180) % 360) - 180) > 0

