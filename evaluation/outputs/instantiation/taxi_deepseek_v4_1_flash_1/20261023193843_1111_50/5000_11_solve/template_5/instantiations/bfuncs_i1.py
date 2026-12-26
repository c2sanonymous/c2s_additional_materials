from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) <= 1

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] < 9000001/1000000

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] < 9000001/1000000

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return pow(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'], 2) + pow(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'], 2) <= 4835703278458517/4835703278458516698824704

