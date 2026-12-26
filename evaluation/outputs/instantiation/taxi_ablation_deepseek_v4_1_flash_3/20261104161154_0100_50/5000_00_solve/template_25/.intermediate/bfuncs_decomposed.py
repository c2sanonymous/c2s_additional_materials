from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] >= var_bindings['v1']['grpid'] + 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] <= var_bindings['v1']['grpid'] + 4

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['timestamp'] < var_bindings['v2']['timestamp']

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] > _N_THRESHOLD_2

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] > _N_THRESHOLD_2

def bfunc_1_c8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['latitude'] != var_bindings['v2']['latitude']

def bfunc_1_c9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['longitude'] != var_bindings['v2']['longitude']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['carid'] == var_bindings['v1']['carid']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['grpid'] > var_bindings['v1']['grpid']

def bfunc_2_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['grpid'] < var_bindings['v2']['grpid']

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(cos(radians(var_bindings['v1']['latitude'])) * ((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']))) / sqrt(pow((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians(var_bindings['v1']['latitude'])), 2) + pow(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'], 2)) <= _N_THRESHOLD_3

