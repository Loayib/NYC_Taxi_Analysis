SELECT 
PULocationID,
PU_Zone,
PU_Borough,
COUNT(VendorID) as total_trips,
AVG(fare_amount) as avg_fare,
AVG(trip_distance) as avg_distance,
SUM(tip_amount) * 100 / SUM(fare_amount)  as avg_tip_pct,
AVG(CASE WHEN CAST(strftime('%H',tpep_pickup_datetime)AS INT) BETWEEN 17 AND 19 THEN 1.0 ELSE 0.0 END) AS peak_hour_share,
AVG(CASE WHEN CAST(strftime('%H',tpep_pickup_datetime)AS INT) BETWEEN 4 AND 6 then 1.0 Else 0.0 END) AS early_morning_share, 
AVG(CASE WHEN DOLocationID IN (1,132,138) THEN 1.0 ELSE 0.0 END) as airport_bound_share
FROM trips
GROUP BY PULocationID,PU_Zone,PU_Borough