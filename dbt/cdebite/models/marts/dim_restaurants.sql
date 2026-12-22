SELECT
    restaurant_id,
    restaurant_name,
    cuisine_type,
    city,
    avg_prep_time_mins,
    is_active,
    created_at,
    updated_at

FROM {{ ref('stg_restaurants') }}