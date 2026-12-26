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
    return var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp'] <= _N_THRESHOLD_6

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)))) >= _N_THRESHOLD_1

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2)))) >= _N_THRESHOLD_1

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) - degrees(atan2(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v3']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v3']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * cos(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude'])))) + 540) % 360 - 180) - 180) <= _N_THRESHOLD_3

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2)))) <= _N_THRESHOLD_2 * min(6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) * sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2) * sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2)))), 6371.0 * 2 * atan2(sqrt(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2)), sqrt(1 - (sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) * sin(radians(var_bindings['v3']['latitude'] - var_bindings['v2']['latitude']) / 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2) * sin(radians(var_bindings['v3']['longitude'] - var_bindings['v2']['longitude']) / 2)))))

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= _N_THRESHOLD_4

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= _N_THRESHOLD_4

def bfunc_5_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['speed'] >= _N_THRESHOLD_4

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= var_bindings['v1']['speed'] - _N_THRESHOLD_5

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= var_bindings['v3']['speed'] - _N_THRESHOLD_5

