SELECT
    ping_id::VARCHAR AS ping_id,
    courier_id::VARCHAR AS courier_id,
    order_id::VARCHAR AS order_id,
    ping_timestamp::TIMESTAMP_TZ AS ping_timestamp,
    received_at::TIMESTAMP_TZ AS received_at,
    latitude::FLOAT AS latitude,
    longitude::FLOAT AS longitude,
    speed_kmh::FLOAT AS speed_kmh,
    heading_deg::FLOAT AS heading_deg,
    accuracy_m::FLOAT AS accuracy_m,
    LOWER(TRIM(courier_status)) AS courier_status,
    battery_pct::INTEGER AS battery_pct

FROM {{ source('raw', 'driver_gps_pings') }}

-- Retain the latest received version of each GPS event.
QUALIFY ROW_NUMBER() OVER (
    PARTITION BY ping_id
    ORDER BY received_at DESC NULLS LAST
) = 1