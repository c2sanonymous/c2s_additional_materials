from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the direction recorded in v1 is greater than or equal to 0 and less than 360"""
    return (var_bindings["v1"]["direction"] >= 0) and (var_bindings["v1"]["direction"] < 360)

