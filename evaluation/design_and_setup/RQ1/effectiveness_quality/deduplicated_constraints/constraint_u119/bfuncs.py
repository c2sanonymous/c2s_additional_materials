from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['grpid'] == var_bindings['v1']['grpid'] + 3

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'] <= 10

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= 0

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['direction'] >= 0

def bfunc_3_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['direction'] < 360

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(6371000 * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)) * atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))), 2) + pow(6371000 * radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']), 2)) <= 7692330757280993/8796093022208

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return sqrt(pow(6371000 * cos(radians((var_bindings['v1']['latitude'] + var_bindings['v2']['latitude']) / 2)) * atan2(sin(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude'])), cos(radians(var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']))) - var_bindings['v1']['speed'] / 3.6 * sin(radians(var_bindings['v1']['direction'])) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2) + pow(6371000 * radians(var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) - var_bindings['v1']['speed'] / 3.6 * cos(radians(var_bindings['v1']['direction'])) * (var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp']), 2)) <= 0.5 * -9058333490988469/562949953421312000 * pow(var_bindings['v2']['timestamp'] - var_bindings['v1']['timestamp'], 2) + 346131102891397469/11258999068426240

