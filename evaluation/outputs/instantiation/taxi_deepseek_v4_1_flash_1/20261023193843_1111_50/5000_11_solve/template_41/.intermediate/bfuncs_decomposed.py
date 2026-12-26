from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['latitude'] - _N_THRESHOLD_1 * var_bindings['v1']['latitude'] - _N_THRESHOLD_1 + var_bindings['v1']['longitude'] - _N_THRESHOLD_2 * var_bindings['v1']['longitude'] - _N_THRESHOLD_2 - _N_THRESHOLD_3 <= 0

