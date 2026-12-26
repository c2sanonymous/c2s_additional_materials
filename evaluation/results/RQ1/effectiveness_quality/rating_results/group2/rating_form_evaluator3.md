# Ratings

| Constraint ID | Rating level | Rating reason |
|---------------|--------------|---------------|
| constraint_u1 | A | The taxis' operating area is geographically limited, and the longitude and latitude bounds match the area in which these vehicles actually appeared. |
| constraint_u6 | B | The longitude and latitude limits are geographically valid but cover the entire globe, so they do not capture the local vehicles' operating area. |
| constraint_u12 | B |  |
| constraint_u17 | A |  |
| constraint_u19 | A |  |
| constraint_u25 | C | direction <= max(complex trigonometric expression, timestamp) ~= 1e9, so the constraint is always true and dimensionally inconsistent |
| constraint_u26 | B | direction <= sqrt(max(timestamp - speed, latitude * timestamp)); the right-hand side is far greater than 360, so the constraint is always true and dimensionally inconsistent |
| constraint_u28 | C | direction >= min(speed, cos(max(speed, longitude) + sqrt(timestamp))) ~= direction >= [-1, 1], so the constraint is always true and dimensionally inconsistent |
| constraint_u35 | B | latitude < sqrt(log(longitude) * longitude) ~= 21 to 24 degrees |
| constraint_u37 | B | latitude <= sqrt(sqrt(log(timestamp))) + log(timestamp) ~= 22.8 degrees |
| constraint_u39 | C | latitude > tan(sin(direction + timestamp)). Adding direction and timestamp before applying sin and tan mixes units, and tan is unstable near its boundaries |
| constraint_u40 | C | latitude >= log(tan(tan(longitude)) + timestamp + direction). The dimensions are inconsistent, and the constraint would be violated for southern cities with latitude below about 20.7 degrees |
| constraint_u42 | C | latitude >= sin(sin(sin(timestamp)) - direction). The right-hand side is in [-1, 1], so the constraint has almost no effect and is dimensionally inconsistent |
| constraint_u43 | C | latitude >= sin(timestamp - speed). The right-hand side is in [-1, 1], so the constraint is almost always true and dimensionally inconsistent |
| constraint_u46 | C | longitude <= tan(latitude) + sqrt(timestamp) ~= 31623, so the constraint is always true and dimensionally inconsistent |
| constraint_u48 | B | longitude >= latitude^2. For Beijing at 40 degrees latitude, this would require longitude >= 1600 degrees, which is far beyond any valid range |
| constraint_u49 | C | speed > -cos(log(longitude)) ~= 0.11 implies the vehicle can never stop, which is unreasonable for taxis and physically meaningless |
| constraint_u51 | C | speed > sin(cos_constant) / timestamp ~= 0, which implies the vehicle cannot stop; this is unreasonable for taxis and physically meaningless |
| constraint_u52 | C | speed >= longitude / direction - longitude * latitude ~= -2999, so the constraint is always true and dimensionally inconsistent |
| constraint_u53 | B | speed >= cos(log(timestamp)) effectively implies that speed should be positive |
| constraint_u54 | B | timestamp < \|speed - 26715\| * 52554 ~= 1.4e9 (about 2014). The intended timestamp upper bound is reasonable, but expressing it via speed mixed with constants is opaque |
| constraint_u56 | B | timestamp > (99798 + direction) * 12619 ~= 1.26e9 (about 2010). The intended timestamp lower bound is reasonable, but expressing it via direction mixed with constants is opaque |
| constraint_u57 | C | timestamp > sqrt(2 * longitude) / (speed + log(longitude)) + latitude ~= 30, so the constraint is always true and dimensionally inconsistent |
| constraint_u58 | B | timestamp > sqrt(direction) + latitude. The right-hand side is at most about 109, while timestamp is about 1e9, so the constraint is always true and dimensionally inconsistent |
| constraint_u59 | C | timestamp >= -min(\|sqrt(direction) + cos(direction)\|, complex constant). The right-hand side is nonpositive, so the constraint is always true and has no physical meaning |
| constraint_u62 | C | Direction, latitude, timestamp, and speed are mixed through multi-layer neg/tan/mul/log/cos/min expressions; this has no physical meaning |
| constraint_u64 | C | Direction and timestamp are mixed through neg/min/tan and then compared with latitude; tan is applied to about -2.95e8, so the expression has no physical meaning |
| constraint_u65 | B | longitude <= log(v2.longitude) * sqrt(nested log/sqrt expression) ~= 111.75 degrees |
| constraint_u66 | B | The constraint longitude <= \|tan_constant - \|v2.longitude\|\| has the intent of an upper longitude bound, but it uses an unpredictable tan constant and compares longitudes across records in an unnatural way |
| constraint_u69 | C | speed < longitude + latitude mixes speed with longitude and latitude, so it has no physical meaning |
| constraint_u70 | C | speed >= cos(\|latitude\|). The right-hand side is in [-1, 1], which implies the vehicle cannot stop; this is unreasonable for taxis and unrelated to v2 |
| constraint_u72 | C | timestamp <= longitude * timestamp ~= 1e11, so the constraint is always true. Multiplying longitude by timestamp has no physical meaning |
| constraint_u74 | C | direction < longitude * v1.longitude ~= 10000 to 18000. The constraint is almost always true and has no physical meaning |
| constraint_u75 | C | A triple-log nesting mixes longitude, timestamp, and latitude to constrain another record's latitude. The expression is extremely opaque and the cross-record dependency has no physical meaning |
| constraint_u76 | C | Timestamp and longitude are fed through deeply nested sqrt/log/neg expressions to constrain latitude; the expression is extremely complex and physically meaningless |
| constraint_u79 | C | the sin(longitude) term uses radians and introduces an unstable offset, so the expression is not intuitive |
| constraint_u81 | B | v2.longitude > sqrt(sqrt(\|v1.longitude\|)) ~= 3.2 degrees |
| constraint_u83 | C | timestamp > speed + latitude. The right-hand side is at most about 340 while timestamp is about 1e9, so the constraint is always true and dimensionally inconsistent |
| constraint_u84 | C | timestamp > cos(multi-layer trigonometric nesting). The right-hand side is in [-1, 1], so the constraint is always true and physically meaningless |
| constraint_u85 | C | It compares timestamp with -log(tan(timestamp) / log(speed)); the dimensions are inconsistent and the expression has no physical meaning |
| constraint_u89 | C | Traveling in the same direction does not imply a separation of at least 886 m. Both sample pairs were several kilometers apart. |
| constraint_u122 | C |  |
| constraint_u125 | B | All three pairs of nearby vehicles were in fact traveling in the same direction, but neighboring vehicles on a two-way road can also travel in opposite directions. |
| constraint_u127 | C |  |
| constraint_u132 | A | Consecutive positions almost coincide when a taxi is stopped. Of the 1,557 pairs with nearly identical positions, 1,449 had zero speed at both times. |
| constraint_u139 | C |  |
| constraint_u141 | C |  |
| constraint_u143 | B |  |
| constraint_u144 | B | The maximum observed speed difference was 66 km/h, but vehicles near each other can encounter different traffic conditions within a minute. |
| constraint_u145 | A | Nearby vehicles may experience the same traffic conditions at the same time. The 74 km/h speed-difference limit is close to the observed maximum of 69 km/h. |
| constraint_u155 | C |  |
| constraint_u157 | C |  |
| constraint_u167 | A |  |
| constraint_u182 | A | Estimating displacement from speed and time is consistent with the laws of motion. The allowance covers the largest underestimate in the sample, about 77 m. |
| constraint_u194 | B | The smaller angle between two directions is inherently no greater than 180°, so this limit says nothing about how slow vehicles turn. |
| constraint_u196 | A | Dividing the turning angle by time measures the rate of turning. The 5.29°/s threshold matches the maximum average turning rate of these relatively fast vehicles. |
| constraint_u242 | A | Nearby vehicles moving quickly in the same direction may experience the same traffic conditions. Their maximum observed speed difference was exactly 18 km/h. |
| constraint_u252 | A |  |
| constraint_u253 | B |  |
| constraint_u254 | A |  |
| constraint_u259 | A | Speed times angular velocity estimates lateral acceleration. This bound also reflects the fact that the direction category did not change in any of the nine high-speed record pairs. |
| constraint_u260 | B |  |
| constraint_u261 | B | The 78 km/h limit matches the observed maximum, but two nearby positions do not suffice to bound a vehicle's instantaneous speed. |
| constraint_u269 | A | Turning angle divided by time gives the average turning rate. The fastest turn in the sample was exactly 90° in one second. |
| constraint_u276 | B | Vehicle acceleration has a physical upper bound, but the records have only whole-second precision. No sample falls within the subsecond window of this constraint. |
| constraint_u277 | B |  |
| constraint_u283 | A |  |
| constraint_u297 | B | The smaller angle between the vehicle's direction and its displacement is inherently at most 180°. Even completely opposite directions satisfy the constraint. |
| constraint_u301 | A | Distance between two positions divided by elapsed time estimates average speed. The 331.55 km/h value corresponds to the extreme inferred from these GPS records. |
| constraint_u314 | B |  |
| constraint_u315 | B |  |
| constraint_u316 | B | The 94 km/h value matches the maximum observed speed difference, but a turn from 315° to 0° is incorrectly calculated as 315°. |
| constraint_u317 | A |  |
| constraint_u318 | A | A vehicle should have a unique position at any given time. Each vehicle in this dataset also had only one position recorded at each reporting time. |
| constraint_u319 | A | A vehicle should have a unique state of motion at any given time. Each vehicle in this dataset also had only one speed and direction recorded at each reporting time. |
| constraint_u321 | C |  |
| constraint_u333 | A |  |
| constraint_u334 | A |  |
| constraint_u335 | B |  |
| constraint_u339 | C |  |
| constraint_u349 | B |  |
| constraint_u350 | B |  |
| constraint_u355 | B |  |
| constraint_u356 | C |  |
| constraint_u357 | B |  |
| constraint_u358 | A |  |
| constraint_u359 | A |  |
| constraint_u360 | C |  |
| constraint_u361 | B |  |
| constraint_u362 | B |  |
| constraint_u363 | A |  |
| constraint_u364 | A |  |
| constraint_u365 | A |  |
| constraint_u366 | C |  |
| constraint_u389 | A | Even when reports from different vehicles are interleaved, the global identifier preserves the reporting order of each vehicle. All 4,902 pairs of consecutive records from the same vehicle conformed. |
| constraint_u405 | C | direction <= min(timestamp - log(speed), timestamp) ~= 1e9, so the constraint is always true, and the "different vehicles" condition is unnecessary |
| constraint_u406 | C | v1.latitude > tan(v2.latitude). Latitude values are fed into tan as radians, which has no physical meaning, and there is no reason to constrain one vehicle's latitude using another vehicle's latitude |
| constraint_u407 | C | v1.latitude >= v2.longitude / v2.timestamp + log(v2.timestamp) ~= 20.7 degrees. It uses another vehicle's timestamp to express a latitude lower bound, which makes the cross-vehicle dependency meaningless |
| constraint_u408 | B | longitude < \|direction + 19711\| ~= 20000. The constraint is always true, and the "different vehicles" condition is unnecessary |
| constraint_u410 | C | longitude <= max(cos(-ts), max(direction, min(ts1, ts2))) ~= 1e9, so the constraint is always true and dimensionally inconsistent |
| constraint_u411 | B | longitude >= 2 * v2.latitude + 3 * \|v1.latitude\|. It has the intent of a longitude lower bound, but it constrains longitude using the absolute latitudes of different vehicles, which uses incompatible quantities |
| constraint_u413 | C | speed >= direction / timestamp^2 ~= 3.6e-16, so the constraint is always true and has no real effect |
| constraint_u414 | C | It mixes timestamp, latitude, longitude, direction, and speed through a highly complex combination of cos/sin/log/max/min/abs; this has no physical meaning |
| constraint_u415 | C | (19025 - longitude) * timestamp ~= 1.9e13, so the constraint is always true. Using the product of longitude and timestamp to constrain another timestamp has no physical meaning |
| constraint_u418 | C | latitude <= max(direction, longitude) + constant_cos. Latitude and direction use different units, so the expression has no physical basis, and the "different vehicles" condition is unnecessary |
| constraint_u419 | C | Longitude, direction, timestamp, latitude, and speed from two different vehicles are mixed via tan/sqrt/log/min to constrain latitude; this has no physical meaning |
| constraint_u420 | B | v2.longitude <= \|sqrt(latitude) + v1.longitude\|. It has the intent of an upper longitude bound, but it mixes sqrt(latitude) with another vehicle's longitude, creating a meaningless cross-vehicle dependency |
| constraint_u421 | C | Multi-layer nested sqrt/min mixes latitude into a timestamp ratio; the expression is extremely opaque and the cross-vehicle dependency has no physical meaning |
| constraint_u422 | C | v2.timestamp > v1.timestamp / \|log(longitude)\|^(1/64). The six nested square roots make the expression extremely opaque, and tying a cross-vehicle time constraint to longitude has no physical meaning |
| constraint_u423 | C | It constrains timestamp by mixing speed, latitude, longitude, direction, and timestamp through sin/tan/sqrt/max/min; the dimensions are inconsistent and the expression has no physical meaning |
| constraint_u424 | C | The dominant term on the right-hand side is about latitude - timestamp ~= -1e9, so the constraint is always true; the entire mixed expression is extremely complex and physically meaningless |
| constraint_u425 | B | The longitude upper bound of about 120 to 121 degrees is reasonable, but the expression takes sqrt of a negative value and introduces another record's latitude through a log term, making the upper bound fluctuate unnaturally |
| constraint_u426 | C | Compares longitude with a multi-layer mix of direction, timestamp, and speed using div/sub/mul/tan/sqrt; it has no physical meaning |
| constraint_u427 | C | Speed, latitude, timestamp, and longitude are mixed through multi-layer max/sub/min/mul/div/neg/log/sqrt expressions; this has no physical meaning |
| constraint_u428 | C | speed >= sin_constant / (-timestamp) ~= a small negative number, so the constraint is always true, dimensionally inconsistent, and physically meaningless |
| constraint_u430 | B | The time gap between any two records of the same vehicle is constrained to within about 14.5 hours. The logic is reasonable, but it applies to all record pairs rather than only adjacent ones, which is too strict for taxis with long operating hours |
| constraint_u431 | C | max(timestamp, longitude) ~= timestamp ~= 1e9, so the direction constraint is always true and dimensionally inconsistent |
| constraint_u432 | C | direction <= min(speed, latitude - sqrt(longitude)) + max(timestamp, direction) ~= 1e9, so the constraint is always true and dimensionally inconsistent |
| constraint_u433 | B | direction >= -(timestamp - 21731) ~= -1e9. Since direction is already nonnegative, the constraint is always true and has no real effect |
| constraint_u434 | C | latitude < max(sin(speed), \|longitude\|) ~= \|longitude\|. Constraining latitude by longitude has no geographic basis |
| constraint_u435 | C | It mixes tan/cos/log of timestamp with latitude; the right-hand side is negative, so the constraint is trivially satisfied and has no physical meaning |
| constraint_u438 | B | longitude >= sqrt(12398.018) ~= 111.35 degrees. The lower bound itself is reasonable, but the expression takes sqrt of a negative value and is attached to an irrelevant "same vehicle" condition |
| constraint_u439 | C | speed > multi-layer nested trigonometric expression / timestamp ~= 0, which implies the vehicle cannot stop; this is unreasonable for taxis |
| constraint_u440 | B | speed > sin(sqrt(latitude)) effectively implies that speed should be positive |
| constraint_u441 | C | speed >= latitude / (timestamp * longitude) ~= 3e-10, so the constraint is always true. Mixing three fields to constrain speed has no physical meaning |
| constraint_u443 | C | timestamp > \|sin(sqrt(30274)) * (direction + v1.timestamp)\|. Adding direction and timestamp together has no physical meaning |
| constraint_u445 | B | timestamp >= sqrt(direction) is always true, and the "same vehicle" condition is irrelevant to this single-record constraint |
| constraint_u458 | C | Under the precondition, speed <= sqrt(sqrt(log(log(timestamp)))) / timestamp ~= 1e-9, which contradicts the precondition speed <= 5.7 and is therefore impossible to satisfy |
| constraint_u459 | C | The equality speed == cos_constant / (timestamp * cos_constant) ~= 0 is almost impossible to satisfy under the precondition speed in [0, 5.7] |
| constraint_u463 | C | direction <= 35474 * 47343 / timestamp^2 ~= 1e-9, which effectively forces direction <= 0 and contradicts the precondition |
| constraint_u466 | C | The equality direction == extremely complex nested trigonometric expression / timestamp ~= 0 is almost impossible to satisfy and has no physical meaning |
| constraint_u467 | C | direction == constant_sin / timestamp ~= 0. This equality is almost impossible to satisfy and has no physical meaning |
| constraint_u473 | A |  |
| constraint_u475 | B |  |
| constraint_u481 | C |  |
| constraint_u482 | A |  |
| constraint_u484 | A |  |
| constraint_u485 | A |  |
| constraint_u529 | C | The absolute direction difference cannot be less than zero, so the constraint cannot test whether the direction agrees with the trajectory under any driving conditions. |
| constraint_u531 | A | Successive samples have a temporal order, and timestamps were strictly increasing in all 4,902 pairs of consecutive records from the same vehicle. |
| constraint_u548 | B | No two vehicles in this dataset reported identical coordinates at nearly the same time. However, rounding positions could cause different vehicles to report the same coordinates. |
| constraint_u564 | C | Opposite directions do not establish that two vehicles are approaching each other. Even the closest sample pair was about 83 m apart, offering little support for the specified minimum separation. |
| constraint_u567 | B | Vehicles traveling at high speeds need to leave space between them. Even the closest pair in the sample was about 370 m apart, so a 10 m lower bound is too permissive. |
| constraint_u573 | C | The bearing calculation misses vehicles to the side, and the closest sample pair was about 328 m apart. This offers little support for a lateral separation threshold of one or two meters. |
