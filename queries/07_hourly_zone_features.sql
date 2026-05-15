SELECT 	CAST(strftime('%H', tpep_pickup_datetime) AS INT) as hour,
PULocationID,
PU_Zone,
PU_Borough,
COUNT(*) as trip_count,
AVG(trip_distance) as avg_distance,
CASE WHEN PULocationID IN (132,138,1) THEN 1 ELSE 0 END as airport_zone,
SUM(total_amount) / SUM(trip_duration_minutes) as avg_rev_per_min
FROM trips
GROUP BY hour,PULocationID,PU_Borough,PU_Zone
