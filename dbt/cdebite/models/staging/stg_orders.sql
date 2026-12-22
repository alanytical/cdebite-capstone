SELECT
    order_id::VARCHAR AS order_id,
    user_id::VARCHAR AS user_id,
    restaurant_id::VARCHAR AS restaurant_id,
    delivery_latitude::NUMBER(9, 6) AS delivery_latitude,
    delivery_longitude::NUMBER(9, 6) AS delivery_longitude,
    courier_id::VARCHAR AS courier_id,
    NULLIF(UPPER(TRIM(promo_code)), '') AS promo_code,
    LOWER(TRIM(order_status)) AS order_status,
    subtotal_amount::NUMBER(10, 2) AS subtotal_amount,
    delivery_fee::NUMBER(10, 2) AS delivery_fee,
    discount_amount::NUMBER(10, 2) AS discount_amount,
    total_amount::NUMBER(10, 2) AS total_amount,
    placed_at::TIMESTAMP_TZ AS placed_at,
    preparing_at::TIMESTAMP_TZ AS preparing_at,
    picked_up_at::TIMESTAMP_TZ AS picked_up_at,
    delivered_at::TIMESTAMP_TZ AS delivered_at,
    cancelled_at::TIMESTAMP_TZ AS cancelled_at,
    updated_at::TIMESTAMP_TZ AS updated_at

FROM {{ source('raw', 'orders') }}