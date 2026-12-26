from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 3

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 60

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 45

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians((var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2)), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), 2))))) >= 0

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 12742000 * asin(sqrt(min(1, max(0, pow(sin(radians((var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2)), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), 2))))) >= var_bindings['v2']['speed'] / 3.6 * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) - 0.5 * 1949125993403083/373833953443840 * pow(var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'], 2) - -426005094913892759/93458488360960

