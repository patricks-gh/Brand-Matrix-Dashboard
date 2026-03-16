{{ config(materialized='view') }}

{% set approved_cols = var('approved_columns') %}

with source as (
    select * from {{ source('gsheets', 'raw_product_list') }}
),

approved as (
    select
        {{ approved_cols | join(', ') }}
    from source
),

cleaned as (
    select
        nullif(trim(product_id::varchar), '') as product_id,
        nullif(trim(sku::varchar), '') as product_sku,
        
        nullif(upper(trim(brand::varchar)), '') as product_brand,
        
        nullif(trim(display_name::varchar), '') as product_display_name,
        nullif(trim(product_name::varchar), '') as product_name,
        
        nullif(
            upper(substring(trim(type::varchar), 1, 1)) || 
            lower(substring(trim(type::varchar), 2))
        , '') as product_type,
        
        nullif(trim(unit::varchar), '') as product_unit,
        lower(trim(status::varchar)) as product_status,

        try_cast(nullif(trim(date_added::varchar), '') || '-01' as date) as product_date_added,
        try_cast(nullif(trim(date_removed::varchar), '') || '-01' as date) as product_date_removed,
        
        loaded_at::timestamp as loaded_at
    from approved
),

final as (
    select * from cleaned where product_date_removed IS NULL and product_status = 'active'
)

SELECT * FROM final 