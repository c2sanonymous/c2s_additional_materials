from math import *
from typing import Any

def bfunc_1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    """the geographic distance between the location of v1 (computed from its longitude and latitude) and the city center does not exceed a certain upper bound"""
    return var_bindings["v1"]["latitude"] - _N_THRESHOLD_1 * var_bindings["v1"]["latitude"] - _N_THRESHOLD_1 + var_bindings["v1"]["longitude"] - _N_THRESHOLD_2 * var_bindings["v1"]["longitude"] - _N_THRESHOLD_2 - _N_THRESHOLD_3 <= 0

