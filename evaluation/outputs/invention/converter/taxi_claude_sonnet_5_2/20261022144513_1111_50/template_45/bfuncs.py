from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """v1, v2, and v3 belong to the same taxi, the grpid of v2 immediately follows the grpid of v1, and the grpid of v3 immediately follows the grpid of v2"""
    return (var_bindings["v1"]["carid"] == var_bindings["v2"]["carid"]) and ((var_bindings["v2"]["carid"] == var_bindings["v3"]["carid"]) and ((var_bindings["v2"]["grpid"] == var_bindings["v1"]["grpid"] + 1) and (var_bindings["v3"]["grpid"] == var_bindings["v2"]["grpid"] + 1)))

def bfunc_2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the absolute difference between the turning rate from v1 to v2 (circular direction difference divided by timestamp difference) and the turning rate from v2 to v3 (circular direction difference divided by timestamp difference) does not exceed a certain reasonable upper bound"""
    return abs((min((abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360), (360 - (abs(var_bindings["v2"]["direction"] - var_bindings["v1"]["direction"]) % 360))) / (var_bindings["v2"]["timestamp"] - var_bindings["v1"]["timestamp"])) - (min((abs(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]) % 360), (360 - (abs(var_bindings["v3"]["direction"] - var_bindings["v2"]["direction"]) % 360))) / (var_bindings["v3"]["timestamp"] - var_bindings["v2"]["timestamp"]))) <= _N_THRESHOLD_1

