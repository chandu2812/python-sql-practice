
CREATE OR REPLACE VIEW vw_route_performance AS
SELECT 
    rt.route,
    rt.daily_target,
    COALESCE(SUM(c.passengers), 0) AS actual_passengers,
    COALESCE(SUM(c.passengers), 0) - rt.daily_target AS variance
FROM route_targets rt
LEFT JOIN clean_transit_trips c 
    ON rt.route = c.route
GROUP BY 
    rt.route, 
    rt.daily_target;

SELECT * FROM vw_route_performance ORDER BY variance DESC;
