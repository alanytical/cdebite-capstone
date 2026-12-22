SELECT
    courier_id,
    city,
    vehicle_type,
    created_at

FROM {{ ref('stg_couriers') }}