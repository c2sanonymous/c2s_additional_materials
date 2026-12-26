# Ratings

| Constraint ID | Rating level | Rating reason |
|---------------|--------------|---------------|
| constraint_u3 | A | The longitude interval [113.8, 114.7] and latitude interval [22.51, 22.76] are valid geographic ranges and are consistent with physical laws. |
| constraint_u5 | B |  |
| constraint_u11 | A |  |
| constraint_u15 | B |  |
| constraint_u18 | A | The timestamps of all contexts fall within the same half-hour window [1302193800, 1302195599]. This window exactly matches the collection period. It respects the physical properties of time being unidirectional and bounded and accurately characterizes the duration of these observations. |
| constraint_u20 | B | Timestamp >0 is always true after the Unix epoch, and the upper bound ≤1302195599 matches the data. The lower bound is left entirely uncharacterized, leaving a weak condition that constrains only the upper bound and mischaracterizes the environment. |
| constraint_u21 | A | The interval (1302193799.999999, 1302195599.000001) matches the time window of the data almost exactly and captures this characteristic well. |
| constraint_u23 | B | A nonempty license plate number is a basic requirement for an identifier. However, carid is always a nonempty string in the data, so this trivial condition says nothing about the current environment. |
| constraint_u27 | C |  |
| constraint_u31 | A |  |
| constraint_u32 | B | id >0 is a reasonable numbering convention, but id is always positive in the data. The constraint is nearly always true and captures no environmental characteristic. |
| constraint_u36 | C |  |
| constraint_u38 | C |  |
| constraint_u41 | C |  |
| constraint_u44 | C |  |
| constraint_u45 | B |  |
| constraint_u47 | C |  |
| constraint_u50 | C |  |
| constraint_u55 | C |  |
| constraint_u60 | A |  |
| constraint_u61 | A |  |
| constraint_u63 | C |  |
| constraint_u67 | C |  |
| constraint_u68 | C |  |
| constraint_u71 | C |  |
| constraint_u73 | C |  |
| constraint_u77 | C |  |
| constraint_u78 | C |  |
| constraint_u80 | C |  |
| constraint_u82 | A |  |
| constraint_u86 | C | The logic is unintelligible. The acceleration directions implied by v1.speed≤3 and v2.speed≥42 contradict each other (low to high speed). In bfunc_7, the bearing toward v2 is subtracted from v2.direction, but fragments of the bearing formula are mixed in, making the meaning unclear. Neither the 0.151 km lower displacement bound nor the 137° upper direction-difference bound has a physical connection to the premise of consecutive records. Only 17 pairs matched, and the thresholds fit noise. |
| constraint_u87 | B | The constraint requires speeds ≥30 km/h and a direction difference ≤0 between the two vehicles (almost identical directions), yet requires displacement >0.7375 km within 48 s. In fact, bfunc_4 uses min(\|Δdir\|, 360−\|Δdir\|) ≤0, forcing the directions to be identical. With grpid values three apart, the displacement threshold of just 0.74 km is inconsistent in scale with the distance traveled at 30 km/h (0.4 km). The combination is physically implausible. Only one pair matched. |
| constraint_u88 | B | The rule that different taxis within 1.853 km of each other within 5 s and traveling at ≥59 km/h differ in speed by at most 20 is physically reasonable, but too broad. |
| constraint_u100 | A | Using the projection of relative position and the relative velocity to determine whether two vehicles are approaching or moving apart is consistent with kinematics. |
| constraint_u107 | B | The rule states that different vehicles within 0.00099 km of each other within 20 s, with v1 traveling at >20 km/h and v2 at >6 km/h, differ in direction by ≤135°. The distance threshold is less than 1 m at speeds as high as 20 km/h, which is physically almost impossible. Only one pair met the premise, so this characterization is unreliable. |
| constraint_u108 | B | The rule that two moving vehicles within 0.048 km of each other within 4 s differ in speed by ≤12 km/h is reasonable in principle. Only one pair met the premise, however, so the 12 km/h threshold has little statistical support and does not adequately characterize the environment. |
| constraint_u110 | B | For different vehicles within 5 s, if the sum of squared position differences is ≤2.8e-8 (about 0.6 m) and the direction difference is zero, the speed difference must be ≤45 km/h. The 45 km/h threshold is too broad (the maximum speed difference in the data is 114 km/h). Only three pairs met the premise, so the rule mischaracterizes the environment. |
| constraint_u112 | B | The rule that different vehicles about 1 km apart within 2 s have v2 speed <87 km/h when v1 speed is ≤10 km/h is physically reasonable. However, 87 km/h is the second-highest speed in the data, so the conclusion imposes essentially no restriction. All 403 observed pairs satisfied it. The characterization is too broad. |
| constraint_u117 | A | For the same vehicle within 1 s, if both speeds exceed 72 km/h, the rate of direction change is ≤7.5 °/s. The dimensions are correct and the rule is physically reasonable. |
| constraint_u118 | B | For the same vehicle at records 2–4 apart, if both speeds are ≤5 km/h, the direction difference is ≤180°. Since 180° is the upper bound on circular angular difference, the conclusion is always true and imposes no restriction. It is physically valid but captures no environmental characteristic. |
| constraint_u119 | B | For the same vehicle at records three apart within 10 s, if v1 is moving, displacement is ≤874.5 m. The rule also checks the ranges of speed and direction. A limit of 874 m in 10 s corresponds to 314 km/h, far beyond a taxi's capability. The threshold is too loose. Only one pair matched. |
| constraint_u126 | B | Different vehicles should not be related |
| constraint_u130 | B |  |
| constraint_u135 | B | Converting displacement to speed and comparing it with the reported speeds at both endpoints is physically reasonable. However, tolerances of 331.5 km/h and 314.5 km/h make the rule almost always true. Only one of 4902 observed pairs failed it, so it clearly characterizes the environment too broadly. |
| constraint_u140 | B |  |
| constraint_u142 | B |  |
| constraint_u147 | A |  |
| constraint_u148 | A |  |
| constraint_u156 | C | The premise requires v1.speed>78 km/h and consecutive records, but the conclusion compares v1.direction with the bearing from v1 to v2 and requires a difference ≤156.7°. The sin/cos parentheses in the bearing calculation do not match, and (x+360)%360 is used for negative angles, confusing the meaning of direction. The threshold of 156.7° covers nearly the entire angular range, so the rule expresses no intelligible physical law. |
| constraint_u159 | B | For the same vehicle within 59 s, if the endpoint speeds exceed 41 and 31 km/h, respectively, displacement exceeds 0.01112 km. This is physically reasonable, but the lower bound is only 11 m and is bound to be met at 41 km/h. All 580 observed pairs satisfied it, so it only weakly characterizes the environment. |
| constraint_u162 | B | For consecutive records of the same vehicle, if v1 speed is >94 km/h, the time difference lies in (0, 122] s. This respects the forward progression of time, but only 11 pairs met the premise. The upper bound of 122 s was fitted to the data and has little general significance. |
| constraint_u163 | A | For the same vehicle within 10 s, if v1 speed is >42 km/h, displacement must exceed 0.01168 km. The lower bound of just 11.7 m is almost always met by a moving vehicle. All 75 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u169 | C | Using velocity-vector difference times time as an approximate upper bound on displacement omits the displacement term at v1 and the acceleration term. Neither the dimensions nor the geometric interpretation hold up. The coefficient 0.669 has no physical connection to the premise (grpid values two apart, within 7 s). Only three pairs matched, so the rule fits noise. |
| constraint_u172 | C | The conclusion compares actual displacement minus v2 speed times time with 0.5×(−1.124)×t² + 2147. The acceleration coefficient is negative and its magnitude is implausible (absolute acceleration ≈1.12 m/s²). The constant 2147 m makes the inequality almost always true. All nine observed pairs satisfied it, so it captures no environmental regularity. |
| constraint_u174 | B | For the same vehicle with grpid values at least two apart, within 1633 s, at speeds ≥60 km/h and with a direction change ≥135°, the displacement rate must be ≤ the average speed ×1.063. The factor 1.063 contradicts the premise of a large direction change. A grpid difference ≥2 also allows an interval of 27 minutes, giving poor physical consistency. All 583 observed pairs satisfied it. The threshold was fitted. |
| constraint_u177 | A | For the same vehicle at records 2–4 apart within 282 s and at speeds ≥53 km/h, the rate of direction change is ≤2.951 °/s. The dimensions are correct and the rule is physically reasonable. However, 2.95 °/s was fitted to the data, and all 962 observed pairs satisfied it, so it characterizes the environment too broadly. |
| constraint_u179 | B | Treating speed difference divided by 3.6 as a change in displacement and comparing it with a×t resembles a kinematic argument. However, the premise fixes the grpid difference at 3 and the time at ≤10 s, and the two directions use separate fitted coefficients (0.4457 and 0.3889). The position term is missing, leaving the physical derivation incomplete. |
| constraint_u180 | A | |
| constraint_u186 | B | For the same vehicle at records 2–4 apart, with direction change >135° and both speeds >16 km/h, displacement is ≤4.075 km. This is physically reasonable, but 4.075 km is too loose an upper bound for records within 30 s. All 530 observed pairs satisfied it, so it mischaracterizes the environment. |
| constraint_u190 | C | The conclusion divides direction difference (degrees) by displacement (km) and uses a dimensionless threshold of 254.4. The units do not work. Dividing min(\|Δ\|%360, 360−\|Δ\|%360) by displacement has no interpretable physical meaning. All 919 observed pairs satisfied it. |
| constraint_u192 | B | The conclusion uses 12742000·asin(...) to scale the central angle directly into meters and compares it with v1.speed/3.6×t − 0.5×(−1.456)×t² − 341.8. The acceleration is negative and the constant term is −341.8 m, making the right-hand side always negative and the inequality always true. This is physically implausible. |
| constraint_u198 | B | For the same vehicle at records 2–4 apart, a speed-change rate ≤0 within 6 s means speed must be monotonically nonincreasing, which is too strict. The premise never held in the data (0 guard matches), making the conclusion vacuously true. It captures no environmental characteristic. |
| constraint_u201 | B | For the same vehicle at records 2–4 apart, if v1 speed is ≥73 km/h, the direction difference is ≤180°. This is physically valid, but 180° is already the upper bound on circular angular difference. The conclusion is always true. All 624 observed pairs satisfied it, so it captures no environmental characteristic. |
| constraint_u229 | B | Approximating lateral acceleration by average speed times angular velocity and comparing it with 15.16 is dimensionally and physically valid. However, only 21 pairs met the premise (consecutive records within 6 s at speeds ≥60 km/h). The threshold of 15.16 was fitted and only weakly characterizes the environment. |
| constraint_u235 | B | For consecutive records of the same vehicle with both speeds ≤10 km/h, displacement is ≤1.42 km. At 10 km/h, 1.42 km takes over eight minutes, whereas consecutive records are usually only tens of seconds apart. The threshold is too loose. All 2097 observed pairs satisfied it, so it mischaracterizes the environment. |
| constraint_u236 | B | For consecutive records of the same vehicle within 59 s with both speeds >41 km/h, displacement exceeds 0.01168 km. The lower bound is only 11.7 m. All 502 observed pairs satisfied it. The rule is physically reasonable but only weakly characterizes the environment. |
| constraint_u244 | B | Approximating angular acceleration by average speed times direction change divided by time and comparing it with 25.71 is dimensionally valid. However, the premise (v1>60 and v2>101 km/h) is too narrow. Only seven pairs matched, so the threshold fits noise and the characterization is unreliable. |
| constraint_u267 | B | For consecutive records of the same vehicle with both speeds >5 km/h, displacement must exceed −1e-6 km. A negative lower bound this close to zero amounts to the trivial statement that displacement is nonnegative. All 2002 observed pairs satisfied it. It captures nothing. |
| constraint_u273 | B | For the same vehicle within 1 s, speed inferred from displacement must be ≤123.9 km/h. This is physically reasonable, but 123.9 km/h is close to the maximum speed in the data. The fitted threshold is extremely permissive (all 52 observed pairs satisfied it), so the characterization is too broad. |
| constraint_u281 | B |  |
| constraint_u282 | B |  |
| constraint_u284 | A |  |
| constraint_u285 | A |  |
| constraint_u287 | B | The rule that consecutive records of the same vehicle with displacement >16.58 km have a direction difference ≤69.72° is intelligible. But 16.58 km is exactly 100.015% of the largest observed displacement between such records (16.577 km). The premise never holds in the data, making the conclusion vacuously true. With no speed condition, the rule is disconnected from the physical meaning of the actual reporting intervals (seconds to hundreds of seconds). |
| constraint_u293 | B | For consecutive records of the same vehicle, if the direction changes by ≥135°, v2 speed is ≤101 km/h. This is physically reasonable, but only 34 pairs met the premise and 101 km/h nearly equals the upper speed limit in the data. The conclusion is almost always true and characterizes the environment only weakly. |
| constraint_u294 | C | The conclusion is displacement (km) × 3600/Δt ≥ 0×min(speed). The right side is always zero, so the inequality reduces to nonnegative displacement and has no connection to the premise of speed >25 km/h. Its physical meaning is unclear (all 1172 observed pairs satisfied it). |
| constraint_u298 | B | For consecutive records of the same vehicle, if v1 speed is >58 km/h, then v1.speed × rate of direction change is ≤3105. This is dimensionally valid, but 3105 is a fitted constant. All 514 pairs meeting the premise satisfied the conclusion, so the characterization is too broad. |
| constraint_u304 | A |  |
| constraint_u312 | B |  |
| constraint_u320 | B | For consecutive records of the same vehicle, the later record must have a later timestamp and the interval must be ≤497 s. This respects the forward progression of time, but 497 s is the largest observed interval between consecutive records. The threshold fits the upper bound without a physical basis. All 4902 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u326 | C |  |
| constraint_u327 | C |  |
| constraint_u328 | C |  |
| constraint_u329 | B |  |
| constraint_u330 | B | Distance divided by speed would be more reasonable |
| constraint_u331 | B |  |
| constraint_u332 | B |  |
| constraint_u336 | A |  |
| constraint_u337 | C | Revised from A to C after group discussion. |
| constraint_u338 | A |  |
| constraint_u340 | A |  |
| constraint_u341 | A |  |
| constraint_u342 | A |  |
| constraint_u343 | A |  |
| constraint_u344 | B |  |
| constraint_u345 | B | For the same vehicle, if the grpid difference is >47, the time difference is >472 s. This respects the principle that later records occur later in time. The minimum observed difference over 6038 pairs was 905 s. The 472 s threshold is far below that minimum and clearly mischaracterizes the environment. |
| constraint_u348 | C | The rule that different positions for the same vehicle imply different times overlooks the possibility of the same position occurring at different times and is physically implausible. It is also a trivial implication of id/position uniqueness and captures no environmental characteristic. |
| constraint_u375 | B | For consecutive records of the same vehicle, the id difference is ≤1406. The id is a record number with no physical connection to vehicle motion. All 4902 observed pairs satisfied the rule. Although it violates no law, it captures no environmental characteristic. |
| constraint_u382 | B | Converting displacement to speed and comparing it with the mean of the two endpoint speeds with a tolerance of 323 km/h is physically reasonable in principle. The tolerance is so large that the rule is almost always true (only one of 4902 observed pairs failed it), so it mischaracterizes the environment. |
| constraint_u388 | B | For consecutive records of the same vehicle, v1.speed × direction change / time is ≤3105. This is dimensionally and physically valid, but 3105 is a fitted constant. All 4902 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u393 | B | For the same vehicle, a larger grpid implies a later timestamp. This respects the physical ordering of records, but all 4902 observed pairs satisfied it. It merely restates the definition of grpid and captures no environmental characteristic. |
| constraint_u395 | B | For different vehicles with timestamps ≤1 s apart, the position difference cannot be ≤3.42e-7 (about 0.6 m), the speed difference ≤1 km/h, and the direction difference ≤45° all at once. This reflects the physical law that different vehicles cannot coincide. However, the premise covers nearly all cross-vehicle pairs in the 30 s window (422876 observed), diluting the constraint. |
| constraint_u400 | C |  |
| constraint_u402 | B | The rule that identical ids imply equality of every other field restates record uniqueness. There are no duplicate ids in the data, so the premise never holds and the conclusion is vacuously true. It captures no environmental characteristic. |
| constraint_u409 | B |  |
| constraint_u412 | C |  |
| constraint_u416 | C |  |
| constraint_u417 | B |  |
| constraint_u429 | C |  |
| constraint_u436 | C |  |
| constraint_u437 | B |  |
| constraint_u442 | C |  |
| constraint_u444 | C |  |
| constraint_u460 | C |  |
| constraint_u462 | C |  |
| constraint_u464 | C |  |
| constraint_u465 | C |  |
| constraint_u468 | A |  |
| constraint_u472 | A |  |
| constraint_u474 | A |  |
| constraint_u476 | A |  |
| constraint_u477 | B | Intuitively, direction changes are more likely at low speed |
| constraint_u478 | A |  |
| constraint_u480 | A |  |
| constraint_u483 | B |  |
| constraint_u486 | C | Revised from A to C after group discussion. |
| constraint_u489 | A | In the condition “speed <1e-6 or direction in [0, 315),” 315 is the maximum direction value in the data. |
| constraint_u490 | B | The condition “speed <2 or direction in [0, 315)” has the same structure as u489. The upper bound of 315° comes directly from the observed maximum. Physically, direction can reach 360°, so this overfits the sample. |
| constraint_u491 | A | A taxi speed of at most 114 km/h is consistent with the vehicle's physical limits. It is well above typical urban speeds but still a reasonable upper bound. The observed maximum is exactly 114 km/h, so the rule accurately captures the upper speed bound in this environment. |
| constraint_u495 | B | Speed ≥0 respects the physical law that speed is nonnegative. It always holds for any vehicle, however, and says nothing about the current environment. |
| constraint_u505 | A | For consecutive records of the same vehicle ≤180 s apart with both speeds >5 km/h, acceleration is ≤10 km/h/s. This is physically reasonable, but 10 km/h/s ≈ 2.78 m/s² is a permissive fitted value. All 2000 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u507 | C | Different vehicles <0.1 km apart, recorded <5 s apart and traveling in nearly opposite directions (180±30° apart), need not have at least one speed <25 km/h. Both oncoming vehicles can exceed 25 km/h. Only one pair matched. This overfits a single sample, and the rule as a whole is physically implausible. |
| constraint_u511 | B | For the same vehicle, a larger grpid implies a later timestamp, consistent with record order. All 4902 observed pairs satisfied it. This follows directly from the definition of grpid and adds no characterization. |
| constraint_u512 | A | For consecutive records of the same vehicle, if v1 speed is >60 km/h and v2 speed is <5 km/h, displacement exceeds 0.005 km. This respects the physical principle that a fast-moving vehicle cannot stop abruptly within a few meters. The lower bound is only 5 m, though, and all 36 observed pairs satisfied it, so the characterization is weak. |
| constraint_u528 | A | For consecutive records of the same vehicle, if v1 speed is >70 km/h, then v2 speed is >10 km/h or displacement is >0.02 km. This is physically reasonable, but two of the 258 observed pairs still failed it (v2 speed ≤10 and displacement ≤20 m). This suggests the thresholds were taken from the edge of the sample. The disjunction also weakens the conclusion. |
| constraint_u534 | A | For the same vehicle with grpid values differing by >1 and both speeds >0, direction change is ≤45°/s. The dimensions are correct and the rule is physically reasonable. With a grpid difference >1, however, the interval can be long (up to hundreds of seconds), making 45°/s very easy to satisfy. All 12 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u547 | B | For the same vehicle at records ≥2 apart within 10 s and with a direction difference ≤5° (approximately straight travel), the speed inferred from displacement differs from the mean speed by ≤10 km/h. This is physically reasonable, but only one pair met the premise, so the threshold lacks statistical support. |
| constraint_u556 | A | Different vehicles recorded within 1 s must be ≥0.001 km apart. This respects the physical law that two vehicles cannot coincide exactly and also captures an environmental characteristic. |
| constraint_u561 | C | For different vehicles within 0.002 km of each other within 1 s, the direction difference is ≤90°. This is physically reasonable, but only one pair met the premise, so the threshold was fitted to a single sample. |
| constraint_u566 | B | For different moving vehicles within 0.1 km of each other within 1 s, the direction difference must be ≤45°. At an intersection their directions may differ considerably, for example when their paths cross. The conclusion is not physically necessary. Only one pair matched, indicating overfitting. |
| constraint_u568 | A | For different vehicles within 1 s traveling at ≥50 km/h in nearly perpendicular directions (90±22.5°), distance must exceed 0.02+0.0005×v_max. Increasing the distance threshold with speed is physically reasonable for crossing traffic, but the speed coefficient of 0.0005 has no physical basis. All 143 observed pairs satisfied it, so the characterization is too broad. |
| constraint_u569 | B | The conclusion is distance >0.02 + 0.0005×v_max. It mixes v_max in km/h with distance in km without a physical basis. The direction condition uses several nested abs/180 operations to express “neither parallel, antiparallel, nor perpendicular,” making it hard to read. All 187 observed pairs satisfied it. It captures no real regularity. |
| constraint_u570 | A | For different vehicles within 1 s at speeds ≥40 km/h, traveling almost parallel (difference ≤5°) and each at nearly 90° to the line joining them, lateral separation must exceed 0.005+5e-5×v_max. This expresses the physical principle that vehicles traveling side by side in the same direction should maintain lateral separation. However, the coefficient 5e-5 lacks a physical basis. All 15 observed pairs satisfied it. |
