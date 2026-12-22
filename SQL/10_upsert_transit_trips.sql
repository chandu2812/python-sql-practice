insert into clean_transit_trips(trip_id,route,passengers)
values
	('T101','Chennai-Central',52),
	('T106','Anna Nagar',39)
on conflict(trip_id)
do update set
	route =EXCLUDED.route,
	passengers=EXCLUDED.passengers;

select * from clean_transit_trips order by trip_id  ;