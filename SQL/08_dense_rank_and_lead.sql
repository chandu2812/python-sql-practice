select 
	trip_id,
	route,
	passengers,
	dense_rank()over(
		order by passengers desc
	) as overall_dense_rank,
	lead(passengers)over (
		partition by route
		order by trip_id
	)as next_trip_passengers
from transit_trips
where passengers is not null 