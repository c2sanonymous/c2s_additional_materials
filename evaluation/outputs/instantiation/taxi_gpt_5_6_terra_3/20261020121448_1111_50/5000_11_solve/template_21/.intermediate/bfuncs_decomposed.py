from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['carid'] == var_bindings['v4']['carid']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['grpid'] == var_bindings['v3']['grpid'] + 1

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v3']['carid']

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['timestamp'] == var_bindings['v3']['timestamp']

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] == var_bindings['v4']['timestamp']

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))))) >= _N_THRESHOLD_2

def bfunc_8_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * pow(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))))) > _N_THRESHOLD_3

def bfunc_9_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians(var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) / 2), 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v4']['latitude'])) * pow(sin(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) / 2), 2))))) > _N_THRESHOLD_3

