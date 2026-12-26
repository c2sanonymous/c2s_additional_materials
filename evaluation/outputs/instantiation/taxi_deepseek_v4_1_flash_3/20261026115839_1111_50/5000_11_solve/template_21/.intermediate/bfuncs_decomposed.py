from math import *
from typing import Any

def bfunc_10_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return pow(var_bindings['v3']['latitude'] - var_bindings['v4']['latitude'], 2) + pow(var_bindings['v3']['longitude'] - var_bindings['v4']['longitude'], 2) <= _N_THRESHOLD_2

def bfunc_11_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction'])) <= _N_THRESHOLD_3

def bfunc_12_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v3']['direction'] - var_bindings['v4']['direction']), 360 - abs(var_bindings['v3']['direction'] - var_bindings['v4']['direction'])) <= _N_THRESHOLD_3

def bfunc_13_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * cos(radians(var_bindings['v1']['direction'])) + (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v1']['direction'])) > 0

def bfunc_14_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v3']['latitude'] - var_bindings['v4']['latitude']) * cos(radians(var_bindings['v4']['direction'])) + (var_bindings['v3']['longitude'] - var_bindings['v4']['longitude']) * cos(radians(var_bindings['v4']['latitude'])) * sin(radians(var_bindings['v4']['direction'])) > 0

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v3']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['carid'] == var_bindings['v4']['carid']

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['carid'] != var_bindings['v4']['carid']

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= _N_THRESHOLD_1

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v3']['timestamp'] - var_bindings['v4']['timestamp']) <= _N_THRESHOLD_1

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_8_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_9_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return pow(var_bindings['v1']['latitude'] - var_bindings['v2']['latitude'], 2) + pow(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'], 2) <= _N_THRESHOLD_2

