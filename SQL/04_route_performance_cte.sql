WITH route_performance AS (
    SELECT 
        rt.route,
        rt.daily_target,
        COALESCE(SUM(t.passengers), 0) AS actual_passengers,
        CASE 
            WHEN COALESCE(SUM(t.passengers), 0) >= rt.daily_target THEN 'Target Met'
            WHEN COALESCE(SUM(t.passengers), 0) > 0 THEN 'Below Target'
            ELSE 'No Trips'
        END AS target_status
    FROM route_targets rt
    LEFT JOIN transit_trips t 
        ON rt.route = t.route
    GROUP BY 
        rt.route, 
        rt.daily_target
)
SELECT 
    route,
	daily_target,
	actual_passengers,
	target_status
FROM route_performance

WHERE target_status='Target Met'
ORDER BY actual_passengers desc;
