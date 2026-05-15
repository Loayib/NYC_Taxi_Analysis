SELECT strftime('%H',tpep_pickup_datetime) as hour,
AVG(fare_amount) as avg_rev_per_trip,
SUM(fare_amount) / SUM(trip_distance) as avg_rev_per_mile,
SUM(fare_amount) / SUM(trip_duration_minutes) AS avg_rev_per_minute
FROM trips
GROUP BY hour
ORDER BY hour