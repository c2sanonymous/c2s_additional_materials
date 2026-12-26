from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 2

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 15

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= 0

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['direction'] >= 0

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['direction'] < 360

def bfunc_1_c8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(6371000 * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)) * atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))), 2) + pow(6371000 * radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']), 2)) <= 2447150105980143/2199023255552

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(6371000 * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)) * atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))) - var_bindings['v2']['speed'] / 3.6 * sin(radians(var_bindings['v2']['direction'])) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2) + pow(6371000 * radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) - var_bindings['v2']['speed'] / 3.6 * cos(radians(var_bindings['v2']['direction'])) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2)) <= 0.5 * -4588090621037863/4081387162304512 * pow(var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'], 2) + 1095249952432805277/510173395288064

