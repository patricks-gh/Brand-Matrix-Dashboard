{{ config(
    materialized='table' 
) }}

with staging as (
    select
        product_brand,
        count(product_id) as product_count
    from {{ ref('stg_product_list') }}
    where product_brand is not null
    group by 1
),

metrics_lookup as (
    select
        product_brand_size,
        product_min_count,
        product_max_count
    from {{ ref('agg_brand_metrics') }}
)

select
    s.product_brand,
    s.product_count,
    m.product_brand_size
from staging s
left join metrics_lookup m
    on s.product_count between m.product_min_count and m.product_max_count
order by s.product_count desc