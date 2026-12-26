from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['carid'] == var_bindings['v3']['carid']

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['grpid'] == var_bindings['v2']['grpid'] + 1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_2_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] >= _N_THRESHOLD_1

def bfunc_2_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_2

def bfunc_2_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp'] >= _N_THRESHOLD_1

def bfunc_2_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp'] <= _N_THRESHOLD_2

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['direction'] >= 0

def bfunc_3_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['direction'] < 360

def bfunc_3_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['direction'] >= 0

def bfunc_3_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['direction'] < 360

def bfunc_3_c8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['direction'] >= 0

def bfunc_3_c9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['direction'] < 360

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_4_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow((var_bindings['v3']['speed'] / 3.6 * sin(radians(var_bindings['v3']['direction'])) - var_bindings['v2']['speed'] / 3.6 * sin(radians(var_bindings['v2']['direction']))) / (var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp']) - (var_bindings['v2']['speed'] / 3.6 * sin(radians(var_bindings['v2']['direction'])) - var_bindings['v1']['speed'] / 3.6 * sin(radians(var_bindings['v1']['direction']))) / (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2) + pow((var_bindings['v3']['speed'] / 3.6 * cos(radians(var_bindings['v3']['direction'])) - var_bindings['v2']['speed'] / 3.6 * cos(radians(var_bindings['v2']['direction']))) / (var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp']) - (var_bindings['v2']['speed'] / 3.6 * cos(radians(var_bindings['v2']['direction'])) - var_bindings['v1']['speed'] / 3.6 * cos(radians(var_bindings['v1']['direction']))) / (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2)) <= _N_THRESHOLD_4 * ((var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp']) / 2) + _N_THRESHOLD_5

