# Ratings

| Constraint ID | Rating level | Rating reason |
|---------------|--------------|---------------|
| constraint_u3 | A |  |
| constraint_u5 | A |  |
| constraint_u11 | A |  |
| constraint_u15 | A |  |
| constraint_u18 | A |  |
| constraint_u20 | B | v1.timestamp > 0 is too broad. |
| constraint_u21 | A |  |
| constraint_u23 | A |  |
| constraint_u27 | C |  |
| constraint_u31 | A |  |
| constraint_u32 | A |  |
| constraint_u36 | C |  |
| constraint_u38 | C |  |
| constraint_u41 | C |  |
| constraint_u44 | C |  |
| constraint_u45 | A |  |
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
| constraint_u82 | C |  |
| constraint_u86 | A | Meaning: In two consecutive contexts from the same taxi, if it goes from nearly stationary (≤3 km/h) to ≥42 km/h within 44 seconds and its displacement is ≥151 m, the angle between its direction of travel in the second context and the bearing of its displacement is at most 137.17°. The modulo operation on the right wraps the difference to [−180°, 180°) before taking its absolute value.<br>The characterization of the environment is too broad but still reasonable. |
| constraint_u87 | B | Meaning: For two contexts from the same taxi three reports apart and within 48 seconds of each other, if both speeds are ≥30 km/h, the speed difference is ≤10 km/h, and the directions are identical, the straight-line distance exceeds 737.5 m.<br>However, the minimum straight-line distance that satisfies the antecedent could be 400 m. This is inconsistent with physical laws. |
| constraint_u88 | A |  |
| constraint_u100 | A |  |
| constraint_u107 | A |  |
| constraint_u108 | B | Inconsistent with physical laws. It overlooks oncoming traffic, intersections, and grade-separated crossings. |
| constraint_u110 | A |  |
| constraint_u112 | B | Inconsistent with physical laws. It overlooks oncoming traffic, intersections, and grade-separated crossings. |
| constraint_u117 | A |  |
| constraint_u118 | B | An angle of at most 180 degrees is always true. |
| constraint_u119 | A |  |
| constraint_u126 | B | Two-way road |
| constraint_u130 | A |  |
| constraint_u135 | B | The threshold of 331.5 km/h is too high. The condition is almost always true. |
| constraint_u140 | B | On a two-way road, one side can be congested while the other remains smooth |
| constraint_u142 | B | On a two-way road, one side can be congested while the other remains smooth |
| constraint_u147 | B | Does not account for location constraints |
| constraint_u148 | A |  |
| constraint_u156 | A |  |
| constraint_u159 | A |  |
| constraint_u162 | B | There is no physical relationship between the speed condition and the reporting interval. |
| constraint_u163 | A |  |
| constraint_u169 | B | Requiring the magnitude of the average acceleration vector to be at most 0.669 m/s² is too strict physically. |
| constraint_u172 | B | The coefficient of delta t in the error term is negative, implying greater accuracy over longer intervals. This is physically implausible and suggests overfitting. |
| constraint_u174 | A |  |
| constraint_u177 | A |  |
| constraint_u179 | B | Requiring the magnitude of the average acceleration vector to be at most 0.4457 m/s² is too strict physically. |
| constraint_u180 | A |  |
| constraint_u186 | A |  |
| constraint_u190 | B | An angle ≤254 degrees is always true. |
| constraint_u192 | A |  |
| constraint_u198 | B | No variables in the contexts satisfy the antecedent, so the constraint always holds in this environment. |
| constraint_u201 | B | An angle ≤180 degrees is always true. |
| constraint_u229 | B | A centripetal acceleration threshold of 15 m/s² is physically too permissive. The condition is almost always true. |
| constraint_u235 | A |  |
| constraint_u236 | A |  |
| constraint_u244 | B | A centripetal acceleration threshold of 0.125 m/s² is physically too strict. |
| constraint_u267 | B | A displacement threshold of 1e-6 m is physically too permissive. The condition is almost always true. |
| constraint_u273 | A |  |
| constraint_u281 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u282 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart, and the derived threshold seems somewhat too loose |
| constraint_u284 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u285 | A |  |
| constraint_u287 | B | The 16 km displacement condition in the antecedent targets outliers. |
| constraint_u293 | A |  |
| constraint_u294 | B | Speed ≥0 is always true. |
| constraint_u298 | B | The direction check overlooks wraparound from 315° to 0°. |
| constraint_u304 | A |  |
| constraint_u312 | A |  |
| constraint_u320 | A |  |
| constraint_u326 | C |  |
| constraint_u327 | C |  |
| constraint_u328 | C |  |
| constraint_u329 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u330 | B | The real-world meaning of distance multiplied by speed is questionable |
| constraint_u331 | A |  |
| constraint_u332 | A |  |
| constraint_u336 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u337 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u338 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u340 | A |  |
| constraint_u341 | A |  |
| constraint_u342 | A |  |
| constraint_u343 | A |  |
| constraint_u344 | B | The generated constraint logic does not match its description |
| constraint_u345 | B | Of limited physical significance. |
| constraint_u348 | A |  |
| constraint_u375 | C | The id has no physical meaning. |
| constraint_u382 | B | A discrepancy of more than 300 km/h is physically implausible. |
| constraint_u388 | B | The direction check overlooks wraparound from 315° to 0°. |
| constraint_u393 | A |  |
| constraint_u395 | B | The conditions are too strict, suggesting overfitting. |
| constraint_u400 | B | The generated constraint logic does not match its description |
| constraint_u402 | A | Checks the uniqueness of the id. |
| constraint_u409 | B |  |
| constraint_u412 | C |  |
| constraint_u416 | C |  |
| constraint_u417 | B |  |
| constraint_u429 | C |  |
| constraint_u436 | C |  |
| constraint_u437 | C |  |
| constraint_u442 | C |  |
| constraint_u444 | C |  |
| constraint_u460 | C |  |
| constraint_u462 | C |  |
| constraint_u464 | C |  |
| constraint_u465 | C |  |
| constraint_u468 | B | The derived threshold seems somewhat too loose |
| constraint_u472 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u474 | A |  |
| constraint_u476 | A |  |
| constraint_u477 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u478 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u480 | B | The derived threshold seems somewhat too loose |
| constraint_u483 | A |  |
| constraint_u486 | B | Does not account for the fact that 0 and 359 degrees are actually only 1 degree apart |
| constraint_u489 | A |  |
| constraint_u490 | B | An angle ≤315 is always true.|
| constraint_u491 | A | |
| constraint_u495 | B | Speed ≥0 is always true. |
| constraint_u505 | A |  |
| constraint_u507 | B |  |
| constraint_u511 | A |  |
| constraint_u512 | A |  |
| constraint_u528 | A |  |
| constraint_u534 | A |  |
| constraint_u547 | A |  |
| constraint_u556 | A |  |
| constraint_u561 | B | A stationary vehicle can face any direction. There is no physical law governing this. |
| constraint_u566 | B | Inconsistent with physical laws. It overlooks oncoming traffic, intersections, and grade-separated crossings. |
| constraint_u568 | B | Inconsistent with physical laws. It overlooks oncoming traffic, intersections, and grade-separated crossings. |
| constraint_u569 | B | Inconsistent with physical laws. It overlooks oncoming traffic, intersections, and grade-separated crossings. |
| constraint_u570 | A |  |
