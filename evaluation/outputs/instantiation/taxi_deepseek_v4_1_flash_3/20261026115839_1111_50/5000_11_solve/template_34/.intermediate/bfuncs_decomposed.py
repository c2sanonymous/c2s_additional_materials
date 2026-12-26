from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] - var_bindings['v1']['grpid'] >= 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] > 0

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= _N_THRESHOLD_2

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= _N_THRESHOLD_3

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']) % 360, 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']) % 360) >= _N_THRESHOLD_4

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)) * 111.32, 2) + pow((var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * 111.32, 2)) / (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) <= (var_bindings['v1']['speed'] + var_bindings['v2']['speed']) / 2 / 3600 * _N_THRESHOLD_5

