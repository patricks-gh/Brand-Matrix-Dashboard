{{ config(
    materialized='table' 
) }}

with staging as (
    select * from {{ ref('stg_product_list') }}
),

aggregated as (
    select
        product_type,
        count(product_id) as product_count
    from staging
    where product_type is not null
    group by 1
)

select * from aggregated
order by product_count desc