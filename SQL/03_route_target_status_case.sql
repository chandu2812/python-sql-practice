-- Write your query in pgAdmin (no AI tools):
SELECT 
    rt.route,
    rt.daily_target,
    COALESCE(SUM(t.passengers), 0) AS actual_passengers,
    CASE 
        WHEN coalesce(sum(t.passengers),0)>=rt.daily_target THEN 'Target Met'
        WHEN coalesce(sum(t.passengers),0)>0  THEN 'Below Target'
        ELSE 'No Trips'
    END AS target_status
FROM route_targets rt
LEFT JOIN transit_trips t 
    ON rt.route = t.route
GROUP BY 
    rt.route, 
    rt.daily_target
ORDER BY 
    actual_passengers DESC;

-- Wrap your previous query as a subquery: below routes
SELECT 
    route,
    daily_target,
    actual_passengers,
    target_status
FROM (
     SELECT 
    rt.route,
    rt.daily_target,
    COALESCE(SUM(t.passengers), 0) AS actual_passengers,
    CASE 
        WHEN coalesce(sum(t.passengers),0)>=rt.daily_target THEN 'Target Met'
        WHEN coalesce(sum(t.passengers),0)>0  THEN 'Below Target'
        ELSE 'No Trips'
    END AS target_status
FROM route_targets rt
LEFT JOIN transit_trips t 
    ON rt.route = t.route
GROUP BY 
    rt.route, 
    rt.daily_target
ORDER BY 
    actual_passengers DESC
    
) AS route_summary
WHERE target_status = 'Below Target';
