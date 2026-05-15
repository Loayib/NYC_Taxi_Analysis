SELECT strftime('%H',tpep_pickup_datetime) as hourly, COUNT(VendorID) as demand, SUM(fare_amount) as revenue
FROM trips
GROUP BY hourly
ORDER BY hourly 
