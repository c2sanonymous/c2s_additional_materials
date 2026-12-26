from math import *
from typing import Any

def bfunc_1_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['carid'] != var_bindings['v2']['carid']

def bfunc_1_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['carid'] == var_bindings['v1']['carid']

def bfunc_1_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['carid'] == var_bindings['v2']['carid']

def bfunc_1_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['grpid'] == var_bindings['v1']['grpid'] + 1

def bfunc_1_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['grpid'] == var_bindings['v2']['grpid'] + 1

def bfunc_1_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] - var_bindings['v2']['timestamp']) <= _N_THRESHOLD_1

def bfunc_1_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v3']['timestamp'] - var_bindings['v4']['timestamp']) <= _N_THRESHOLD_1

def bfunc_2_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['timestamp'] > var_bindings['v1']['timestamp']

def bfunc_2_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['timestamp'] > var_bindings['v2']['timestamp']

def bfunc_3_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v1']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v2']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v3']['speed'] >= _N_THRESHOLD_3

def bfunc_3_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return var_bindings['v4']['speed'] >= _N_THRESHOLD_3

def bfunc_4_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v1']['direction'] - var_bindings['v3']['direction']), 360 - abs(var_bindings['v1']['direction'] - var_bindings['v3']['direction'])) <= _N_THRESHOLD_4

def bfunc_4_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return min(abs(var_bindings['v2']['direction'] - var_bindings['v4']['direction']), 360 - abs(var_bindings['v2']['direction'] - var_bindings['v4']['direction'])) <= _N_THRESHOLD_4

def bfunc_5_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) / 2), 2) + cos(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * pow(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) / 2), 2))) >= _N_THRESHOLD_5

def bfunc_5_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return 2 * 6371 * asin(sqrt(pow(sin(radians(var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) / 2), 2) + cos(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v4']['latitude'])) * pow(sin(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) / 2), 2))) >= _N_THRESHOLD_5

def bfunc_6_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v3']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v3']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * cos(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])))) - var_bindings['v1']['direction'] + 540) % 360 - 180) <= _N_THRESHOLD_6

def bfunc_6_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])) * cos(radians(var_bindings['v3']['latitude'])), cos(radians(var_bindings['v1']['latitude'])) * sin(radians(var_bindings['v3']['latitude'])) - sin(radians(var_bindings['v1']['latitude'])) * cos(radians(var_bindings['v3']['latitude'])) * cos(radians(var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])))) - var_bindings['v3']['direction'] + 540) % 360 - 180) <= _N_THRESHOLD_6

def bfunc_6_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v4']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v4']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v4']['latitude'])) * cos(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])))) - var_bindings['v2']['direction'] + 540) % 360 - 180) <= _N_THRESHOLD_6

def bfunc_6_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs((degrees(atan2(sin(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])) * cos(radians(var_bindings['v4']['latitude'])), cos(radians(var_bindings['v2']['latitude'])) * sin(radians(var_bindings['v4']['latitude'])) - sin(radians(var_bindings['v2']['latitude'])) * cos(radians(var_bindings['v4']['latitude'])) * cos(radians(var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])))) - var_bindings['v4']['direction'] + 540) % 360 - 180) <= _N_THRESHOLD_6

def bfunc_7_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) > 0

def bfunc_7_c10(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) > (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])

def bfunc_7_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) > 0

def bfunc_7_c3(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) < (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])

def bfunc_7_c4(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) > 0

def bfunc_7_c5(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) < (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])

def bfunc_7_c6(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) < 0

def bfunc_7_c7(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) < 0

def bfunc_7_c8(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) > (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])

def bfunc_7_c9(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) < 0

def bfunc_8_c1(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']) == 0

def bfunc_8_c2(var_bindings: dict[str, dict[str, Any]]) -> bool:
    return abs(var_bindings['v1']['timestamp'] + (var_bindings['v3']['timestamp'] - var_bindings['v1']['timestamp']) * (((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude'])) / ((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']))) - (var_bindings['v2']['timestamp'] + (var_bindings['v4']['timestamp'] - var_bindings['v2']['timestamp']) * (((var_bindings['v2']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) - (var_bindings['v2']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v3']['longitude'] - var_bindings['v1']['longitude'])) / ((var_bindings['v3']['longitude'] - var_bindings['v1']['longitude']) * (var_bindings['v4']['latitude'] - var_bindings['v2']['latitude']) - (var_bindings['v3']['latitude'] - var_bindings['v1']['latitude']) * (var_bindings['v4']['longitude'] - var_bindings['v2']['longitude']))))) >= _N_THRESHOLD_8

