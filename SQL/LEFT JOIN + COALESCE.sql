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

-- Your Task. Write a query starting from route_targets using a LEFT JOIN to transit_trips so all 5 routes appear—even Velachery—showing route, daily_target, and actual_passengers (use COALESCE(SUM(t.passengers), 0) so Velachery displays 0 instead of NULL).
select rt.route,rt.daily_target,
		COALESCE(sum(t.passengers),0) AS actual_passengers
FROM route_targets rt
left join transit_trips t 
	on rt.route = t.route
group by 
	rt.route,rt.daily_target
order by
   actual_passengers desc;
