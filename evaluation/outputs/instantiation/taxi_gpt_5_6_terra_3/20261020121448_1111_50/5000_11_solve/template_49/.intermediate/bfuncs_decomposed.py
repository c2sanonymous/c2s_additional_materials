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
    return var_bindings['v1']['timestamp'] < var_bindings['v2']['timestamp']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] < var_bindings['v3']['timestamp']

def bfunc_2_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_1

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 0

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['latitude'] >= -90

def bfunc_4_c10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['longitude'] <= 180

def bfunc_4_c11(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['longitude'] >= -180

def bfunc_4_c12(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['longitude'] <= 180

def bfunc_4_c13(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) <= _N_THRESHOLD_2

def bfunc_4_c14(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) <= _N_THRESHOLD_2

def bfunc_4_c15(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))))) <= _N_THRESHOLD_2

def bfunc_4_c16(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(degrees(atan2(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']))))) <= _N_THRESHOLD_2

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['latitude'] <= 90

def bfunc_4_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['latitude'] >= -90

def bfunc_4_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['latitude'] <= 90

def bfunc_4_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['latitude'] >= -90

def bfunc_4_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['latitude'] <= 90

def bfunc_4_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['longitude'] >= -180

def bfunc_4_c8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['longitude'] <= 180

def bfunc_4_c9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['longitude'] >= -180

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] / 3.6 * (var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp']) <= sqrt(pow(6371000 * cos(radians(var_bindings['v1']['latitude'])) * atan2(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']))), 2) + pow(6371000 * radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']), 2)) + 0.5 * _N_THRESHOLD_3 * (pow(var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'], 2) + pow(var_bindings['v3']['timestamp'] - var_bindings['v2']['timestamp'], 2)) + _N_THRESHOLD_4

