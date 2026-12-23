create table sample_orders (
	order_id SERIAL primary key ,
	order_date timestamp,
	amount numeric(10,2)
);
insert into sample_orders(order_date,amount) values
('2026-10-12 09:15:00', 250.00),
('2026-10-28 14:30:00', 400.00),
('2026-11-05 11:00:00', 150.00),
('2026-11-19 18:45:00', 600.00),
('2026-12-03 10:20:00', 320.00);
select 
	DATE_TRUNC('month',order_date)::date as order_month,
	count(order_id )as total_orders ,
	sum(amount) as total_amount
from sample_orders
group by order_month
order by order_month ;
	
	
