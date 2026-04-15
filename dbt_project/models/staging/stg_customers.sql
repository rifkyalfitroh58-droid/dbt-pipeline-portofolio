with source as (
    select * from {{ source('raw', 'customers') }}
),

renamed as (
    select
        customer_id,
        customer_unique_id,
        lower(customer_city)  as customer_city,
        upper(customer_state) as customer_state
    from source
    where customer_id is not null
)

select * from renamed