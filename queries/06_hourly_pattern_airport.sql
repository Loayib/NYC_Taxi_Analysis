SELECT
    CASE
        WHEN PU_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_pickup'
        WHEN DO_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_dropoff'
        ELSE 'city'
    END AS trip_type,
    strftime('%H',tpep_pickup_datetime) AS hour, SUM(fare_amount + tip_amount) / SUM(trip_duration_minutes) as revenue_per_min
FROM trips
GROUP BY hour,trip_type
