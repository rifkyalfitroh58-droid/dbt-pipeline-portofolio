with orders as (
    select * from {{ ref('stg_orders') }}
),

customers as (
    select * from {{ ref('stg_customers') }}
),

enriched as (
    select
        o.order_id,
        o.order_status,
        o.purchased_at,
        o.delivered_at,
        o.estimated_delivery_at,

        extract(
            day from (o.delivered_at - o.purchased_at)
        ) as delivery_days,

        case
            when o.delivered_at <= o.estimated_delivery_at then true
            else false
        end as is_on_time,

        c.customer_city,
        c.customer_state

    from orders o
    left join customers c on o.customer_id = c.customer_id
)

select * from enriched