SELECT COUNT(*) as trip_count, PU_Zone
FROM trips
GROUP BY PU_Zone
ORDER BY trip_count DESC LIMIT 10;