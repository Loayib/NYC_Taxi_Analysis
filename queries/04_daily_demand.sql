SELECT strftime('%H',tpep_pickup_datetime) as hourly,
    CASE CAST(strftime('%w', tpep_pickup_datetime) AS INTEGER)
        WHEN 0 THEN 'Sunday'                
        WHEN 1 THEN 'Monday'
        WHEN 2 THEN 'Tuesday'
        WHEN 3 THEN 'Wednesday'
        WHEN 4 THEN 'Thursday'
        WHEN 5 THEN 'Friday'
        WHEN 6 THEN 'Saturday'
    END as week_day
, COUNT(VendorID) as trip_count
FROM trips
GROUP BY week_day, hourly
ORDER BY CAST(strftime('%w', tpep_pickup_datetime) AS INTEGER) ASC 
