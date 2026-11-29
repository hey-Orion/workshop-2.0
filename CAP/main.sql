here are the codes many of these codes and functions were new to me
so these are the three layers (cold, helped and code=needed diract code)

orders(order_id, customer_id, order_date, amount, status)
customers(customer_id, name, country)
prices(ticker, trade_date, close)


select name, country cold
from customers
where country = 'Germany'
order by name 

select helped
    status,
    sum(amount) as total_amount,
    count(*) as order_count
from orders 
group by status;

select helped
    status
from orders
group by status
having count(*) >;

select code
    c.customer_id,
    c.name,
    coalesce(sum(o.amount), 0) as total_amount
from customers c 
left join orders o on o.customer_id = c.customer_id
group by 
    c.customer_id,
    c.name;

select code 
    customer_id,
    order_id,
    amount,
    case 
        when amount >= 100 then 'large'
        else 'small'
    end as order_size
from orders;

select helped
    c.customer_id,
    c.name
from customers c 
left join orders o 
    on o.customer_id = c.customer_id
where order_id is NULL;

select code
    c.country,
    coalesce(sum(o.amount), 0) as total_amount
from customers c 
left join orders o 
    on o.customer_id = c.customer_id
group by c.country;

select code 
    order_id,
    customer_id,
    order_date,
    amount,
    status
from orders 
where amount > (
    select avg(amount) as avg_amount
    from orders 
);

with customer_order_counts as ( code 
    select 
        customer_id,
        count(*) as order_count
    from orders 
    group by customer_id
)
select
    c.customer_id,
    c.name,
    coc.order_count
from customers c 
join customer_order_counts coc 
    on c.customer_id = o.customer_id
where coc.order_count > 3;

select code 
    date_trunc('month', order_date)::date as order_month,
    sum(amount) as total_amount
from orders 
group by date_trunc('month', order_date):: date 
order by order_month;

with ranked_orders as ( code 
    select
        order_id,
        customer_id,
        order_date,
        amount,
        status,
        row_number() over (
            partition by customer_id
            order by amount desc, order_date desc, order_id desc
        ) as rn 
    from orders 
)
select
    order_id,
    customer_id,
    order_date,
    amount,
    status
from ranked_orders
wher rnk = 1;

select code 
    order_id,
    customer_id,
    order_date,
    amount,
    sum(amount) over (
        partition by customer_id order by order_date, order_id
        row between unbounded preceding and current row 
    ) as running_total
from orders 
order by customer_id, order_date, order_id;

with lagged_prices as ( code 
    select
        ticker,
        trade_date,
        close,
        lag(close) over (
            partition by ticker 
            order by trade_date
        ) as prev_close
    from orders 
)
select 
    ticekr,
    trade_date,
    close,
    prev_close,
    case
        when prev_close is null or prev_close = 0 then null 
        else ((close - prev_close) / prev_close) * 100.0
    end as pct_change
from lagged_prices
order by ticker, trade_date;

select code 
    ticker,
    trade_date,
    close,
    avg(close) over (
        partition by ticker 
        order by trade_date
        row between 6 preceding as current row 
    ) as moving_avg_7d
from prices
order by ticker, trade_date;

here are the qs
What's the difference between WHERE and HAVING?

where filters before grouping and having filters after grouping 

What's the difference between ROW_NUMBER, RANK and DENSE_RANK?

dont know the answer 
