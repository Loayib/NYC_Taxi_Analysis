SELECT
    CASE
        WHEN PU_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_pickup'
        WHEN DO_Zone IN ('LaGuardia Airport', 'JFK Airport', 'Newark Airport') THEN 'airport_dropoff'
        ELSE 'city'
    END AS trip_type,
    SUM(fare_amount + tip_amount) / COUNT(VendorID) as fare_per_trip,
    SUM(fare_amount + tip_amount) / SUM(trip_distance) as revenue_per_mile,
    SUM(fare_amount+tip_amount) / SUM(trip_duration_minutes) as revenue_per_min
FROM trips
GROUP BY trip_type