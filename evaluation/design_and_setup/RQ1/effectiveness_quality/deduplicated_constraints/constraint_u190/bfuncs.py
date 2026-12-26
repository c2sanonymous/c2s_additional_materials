from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] - var_bindings['v1']['grpid'] >= 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 179

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'], 2) + pow((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)), 2)) * 111.32 >= 7915692360971477/4503599627370496

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']) % 360, 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']) % 360) / (sqrt(pow(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'], 2) + pow((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)), 2)) * 111.32) <= 8949697668532679/35184372088832

