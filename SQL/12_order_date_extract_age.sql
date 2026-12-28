select 
	order_id,
	order_date::date as order_day,
	extract(month from order_date) as order_month_num,
	extract(dow from order_date)as day_of_week_num,
	age(current_date,order_date::date)as order_age,
	amount
from sample_orders
order by order_date desc;