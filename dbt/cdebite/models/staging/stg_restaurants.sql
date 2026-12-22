SELECT
    restaurant_id::VARCHAR AS restaurant_id,
    TRIM(restaurant_name) AS restaurant_name,
    LOWER(TRIM(cuisine_type)) AS cuisine_type,
    INITCAP(TRIM(city)) AS city,
    TRIM(street_address) AS street_address,
    latitude::NUMBER(9, 6) AS latitude,
    longitude::NUMBER(9, 6) AS longitude,
    avg_prep_time_mins::INTEGER AS avg_prep_time_mins,
    is_active::BOOLEAN AS is_active,
    created_at::TIMESTAMP_TZ AS created_at,
    updated_at::TIMESTAMP_TZ AS updated_at

FROM {{ source('raw', 'restaurants') }}