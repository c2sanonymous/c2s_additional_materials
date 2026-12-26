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

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= _N_THRESHOLD_2

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= _N_THRESHOLD_2

def bfunc_2_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['speed'] >= _N_THRESHOLD_2

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v2']['direction'] - var_bindings['v1']['direction']), 360 - abs(var_bindings['v2']['direction'] - var_bindings['v1']['direction'])) <= _N_THRESHOLD_3

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v3']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v3']['direction'] - var_bindings['v2']['direction'])) <= _N_THRESHOLD_3

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2)))) >= _N_THRESHOLD_4

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 111.195 * sqrt(pow((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2)) - min(1, max(0, ((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2)) * ((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2))) + (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude'])) / (pow((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2)), 2) + pow(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude'], 2) + 1e-12))) * ((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2))), 2) + pow(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'] - min(1, max(0, ((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2)) * ((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2))) + (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude'])) / (pow((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v3']['latitude']) / 2)), 2) + pow(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude'], 2) + 1e-12))) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']), 2)) <= _N_THRESHOLD_5

