{{ config(
    materialized='table' 
) }}

with base_counts as (
    select
        product_brand,
        count(product_id) as product_count
    from {{ ref('stg_product_list') }}
    where product_brand is not null
    group by 1
),

size_buckets as (
    select
        product_brand,
        product_count,
        case
            when product_count >= 40 then 'Large (40+ Products)'
            when product_count >= 20 then 'Medium (20-39 Products)'
            else 'Small (<20 Products)'
        end as product_brand_size,
        
        case
            when product_count >= 40 then 40
            when product_count >= 20 then 20
            else 0
        end as product_min_count,
        
        case
            when product_count >= 40 then 300
            when product_count >= 20 then 39
            else 19
        end as product_max_count
        
    from base_counts
),

final_aggregation as (
    select
        product_brand_size,
        count(product_brand) as product_total_brands_in_tier,
        sum(product_count) as product_total_products_in_tier,
        product_min_count,
        product_max_count
    from size_buckets
    group by 1, 4, 5
)

select * from final_aggregation
order by product_min_count desc