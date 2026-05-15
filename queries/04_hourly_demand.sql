SELECT strftime('%H',tpep_pickup_datetime) as hourly, COUNT(VendorID) as trip_count
FROM trips
GROUP BY hourly
ORDER BY hourly;
