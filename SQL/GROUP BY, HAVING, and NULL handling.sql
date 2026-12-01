DROP TABLE IF EXISTS transit_trips;

CREATE TABLE transit_trips (
    trip_id SERIAL PRIMARY KEY,
    bus_id VARCHAR(10),
    route VARCHAR(50),
    passengers INT,
    trip_date DATE
);

INSERT INTO transit_trips (bus_id, route, passengers, trip_date) VALUES
('B101', 'Chennai-Central', 45, '2026-12-01'),
('B102', 'Tambaram', NULL, '2026-12-01'),
('B103', 'Chennai-Central', 30, '2026-12-01'),
('B104', 'Adyar', 15, '2026-12-01'),
('B105', 'Tambaram', 50, '2026-12-01'),
('B106', 'Adyar', NULL, '2026-12-01'),
('B107', 'Guindy', 60, '2026-12-01');

-- Write your query below:
--• Goal. Find the total passengers and number of valid trips (where passengers is not null) for each route, showing only routes that carried 40 or more total passengers, sorted from highest total passengers to lowest.
--• Key Hints. Use WHERE passengers IS NOT NULL to filter out missing values first, group by route, and use HAVING SUM(passengers) >= 40 to filter the grouped totals.
SELECT route,
		sum(passengers) AS total_passengers,
		count(trip_id) AS valid_trips
FROM transit_trips
WHERE passengers IS NOT NULL 
GROUP BY route
HAVING sum(passengers)>=40
ORDER BY total_passengers DESC ;

DROP TABLE IF EXISTS route_targets;

CREATE TABLE route_targets (
    route VARCHAR(50) PRIMARY KEY,
    daily_target INT
);

INSERT INTO route_targets (route, daily_target) VALUES
('Chennai-Central', 70),
('Tambaram', 60),
('Adyar', 30),
('Guindy', 50),
('Velachery', 40);  -- Note: Velachery had 0 trips today!

select rt.route,rt.daily_target,
		COALESCE(sum(t.passengers),0) AS actual_passengers
FROM route_targets rt
left join transit_trips t 
	on rt.route = t.route
group by 
	rt.route,rt.daily_target
order by
   actual_passengers desc;
