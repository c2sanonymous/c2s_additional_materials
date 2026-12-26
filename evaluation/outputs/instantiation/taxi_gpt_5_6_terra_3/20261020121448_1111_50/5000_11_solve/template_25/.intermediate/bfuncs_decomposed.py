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

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] == var_bindings['v4']['timestamp']

def bfunc_4_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_4_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371000 * acos(max(-1, min(1, sin(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))))) <= _N_THRESHOLD_2

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371000 * acos(max(-1, min(1, sin(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v3']['latitude'])) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * cos(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']))))) <= _N_THRESHOLD_2

def bfunc_5_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371000 * acos(max(-1, min(1, sin(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v4']['latitude'])) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v4']['latitude'])) * cos(radians(var_bindings['v4']['longitude'] - var_bindings['v1']['longitude']))))) <= _N_THRESHOLD_2

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 0

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['speed'] >= 0

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(6371000 * cos(radians(var_bindings['v1']['latitude'])) * (atan2(sin(radians(var_bindings['v4']['longitude'] - var_bindings['v3']['longitude'])), cos(radians(var_bindings['v4']['longitude'] - var_bindings['v3']['longitude']))) - atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) - (var_bindings['v3']['speed'] / 3.6 * sin(radians(var_bindings['v3']['direction'])) - var_bindings['v1']['speed'] / 3.6 * sin(radians(var_bindings['v1']['direction']))) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2) + pow(6371000 * (radians(var_bindings['v4']['latitude'] - var_bindings['v3']['latitude']) - radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude'])) - (var_bindings['v3']['speed'] / 3.6 * cos(radians(var_bindings['v3']['direction'])) - var_bindings['v1']['speed'] / 3.6 * cos(radians(var_bindings['v1']['direction']))) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2)) <= 0.5 * _N_THRESHOLD_3 * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']) + _N_THRESHOLD_4

