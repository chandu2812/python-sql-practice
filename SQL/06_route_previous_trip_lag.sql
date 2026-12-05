-- Write your LAG() query in pgAdmin (no AI tools):
SELECT 
    trip_id,
    route,
    passengers,
    LAG(passengers) OVER (
        PARTITION BY route order by trip_id
    ) AS previous_trip_passengers
FROM transit_trips
WHERE passengers IS NOT NULL;
