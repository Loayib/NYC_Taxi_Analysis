SELECT
    CASE
        WHEN PU_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_pickup'
        WHEN DO_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_dropoff'
        ELSE 'city'
    END AS trip_type,
    COUNT(*) AS trip_count
FROM trips
GROUP BY trip_type
