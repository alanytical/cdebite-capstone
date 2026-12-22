SELECT
    courier_id::VARCHAR AS courier_id,
    TRIM(full_name) AS full_name,
    NULLIF(TRIM(phone_number), '') AS phone_number,
    INITCAP(TRIM(city)) AS city,
    LOWER(TRIM(vehicle_type)) AS vehicle_type,
    created_at::TIMESTAMP_TZ AS created_at

FROM {{ source('raw', 'couriers') }}