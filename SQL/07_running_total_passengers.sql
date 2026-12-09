select 
	trip_id,route,passengers,
	sum(passengers) over(partition by route
	order by trip_id) as running_route_passengers
from transit_trips
where passengers is not null;