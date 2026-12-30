merge into clean_transit_trips as target
using(
	values
		('T104','Adyar',40),
		('T107','Thiruvanmiyur', 29)
) as source(trip_id,route,passengers)
on target.trip_id=source.trip_id
when matched then 
	update set
		route=source.route,
		passengers = source.passengers

when not matched then
	insert(trip_id,route,passengers)
	values(source.trip_id,source.route,source.passengers);

select*from clean_transit_trips order by trip_id;