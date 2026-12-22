SELECT
    event_id::VARCHAR AS event_id,
    session_id::VARCHAR AS session_id,
    user_id::VARCHAR AS user_id,
    order_id::VARCHAR AS order_id,
    restaurant_id::VARCHAR AS restaurant_id,
    LOWER(TRIM(event_name)) AS event_name,
    event_timestamp::TIMESTAMP_TZ AS event_timestamp,
    ingested_at::TIMESTAMP_TZ AS ingested_at,
    NULLIF(UPPER(TRIM(promo_code)), '') AS promo_code,
    LOWER(TRIM(device_platform)) AS device_platform,
    TRIM(app_version) AS app_version,
    INITCAP(TRIM(city)) AS city,
    event_properties::VARCHAR AS event_properties

FROM {{ source('raw', 'app_events') }}