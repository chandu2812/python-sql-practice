select  trip_id,
		bus_id,
		route,
		passengers,
		ROW_NUMBER() over(
			partition by route 
			order by passengers desc
			) as trip_rank
from transit_trips
where passengers is not null;
	