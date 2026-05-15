WITH zone_summary AS (
    SELECT 
        PU_Zone,
        COUNT(*) AS trip_counts,
        SUM(fare_amount) AS total_revenue,
        AVG(fare_amount) AS avg_revenue_per_trip
    FROM trips
    GROUP BY PU_Zone
),
ranked_zones AS (
    SELECT
        PU_Zone,
        trip_counts,
        total_revenue,
        avg_revenue_per_trip,
        RANK() OVER (ORDER BY total_revenue DESC) AS revenue_rank,
        RANK() OVER (ORDER BY trip_counts DESC) AS busiest_rank
    FROM zone_summary
)
SELECT 
    PU_Zone,
    trip_counts,
    ROUND(total_revenue, 2) AS total_revenue,
    ROUND(avg_revenue_per_trip, 2) AS avg_revenue_per_trip,
    revenue_rank,
    busiest_rank,
    busiest_rank - revenue_rank AS rank_gap
FROM ranked_zones
ORDER BY revenue_rank
LIMIT 11