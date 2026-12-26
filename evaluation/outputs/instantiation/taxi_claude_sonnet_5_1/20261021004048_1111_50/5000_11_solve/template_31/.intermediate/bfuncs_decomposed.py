from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] >= var_bindings['v1']['grpid'] + 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] <= var_bindings['v1']['grpid'] + 4

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] > _N_THRESHOLD_1

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] > _N_THRESHOLD_1

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v2']['direction'])) <= _N_THRESHOLD_2

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 2 * 6371 * asin(sqrt(pow(sin((radians(var_bindings['v2']['latitude']) - radians(var_bindings['v1']['latitude'])) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin((radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) / 2), 2))) > _N_THRESHOLD_3

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction']), 360 - abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v1']['direction'])) <= _N_THRESHOLD_4

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v2']['direction']), 360 - abs((degrees(atan2(sin(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude']) - radians(var_bindings['v1']['longitude'])))) + 360) % 360 - var_bindings['v2']['direction'])) <= _N_THRESHOLD_4

