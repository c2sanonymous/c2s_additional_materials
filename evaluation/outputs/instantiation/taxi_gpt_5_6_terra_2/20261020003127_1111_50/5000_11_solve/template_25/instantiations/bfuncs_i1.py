from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= 999999/1000000

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) > 8084423587351193/1125899906842624

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 6371 * 2 * asin(sqrt(pow(sin(radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * pow(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) <= 3143802530484525/140737488355328

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 32

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 32

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v1']['direction'] - degrees(atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v2']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v2']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])))) + 540) % 360 - 180) <= 7571212373376979/1125899906842624

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((var_bindings['v2']['direction'] - degrees(atan2(sin(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v1']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v1']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v1']['longitude'] - var_bindings['v2']['longitude'])))) + 540) % 360 - 180) <= 7571212373376979/1125899906842624

