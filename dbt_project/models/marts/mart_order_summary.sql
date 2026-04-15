with orders as (
    select * from {{ ref('int_orders_enriched') }}
),

summary as (
    select
        customer_state,
        customer_city,
        count(order_id)                                             as total_orders,
        round(avg(delivery_days)::numeric, 1)                      as avg_delivery_days,
        sum(case when is_on_time then 1 else 0 end)                as on_time_deliveries,
        round(
            100.0 * sum(case when is_on_time then 1 else 0 end)
            / nullif(count(order_id), 0)
        , 2)                                                        as on_time_rate_pct

    from orders
    where order_status = 'delivered'
    group by 1, 2
)

select * from summary
order by total_orders desc