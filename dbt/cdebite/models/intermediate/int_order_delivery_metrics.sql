SELECT
    order_id,

    DATEDIFF(
        'second', placed_at, preparing_at
    ) / 60.0 AS preparation_wait_mins,

    DATEDIFF(
        'second', preparing_at, picked_up_at
    ) / 60.0 AS preparation_to_pickup_mins,

    DATEDIFF(
        'second', picked_up_at, delivered_at
    ) / 60.0 AS delivery_travel_mins,

    DATEDIFF(
        'second', placed_at, delivered_at
    ) / 60.0 AS total_delivery_mins,

    DATEDIFF(
        'second', placed_at, cancelled_at
    ) / 60.0 AS time_to_cancel_mins,

    CASE
        WHEN order_status = 'delivered' THEN 1
        ELSE 0
    END AS is_delivered,

    CASE
        WHEN order_status = 'cancelled' THEN 1
        ELSE 0
    END AS is_cancelled

FROM {{ ref('stg_orders') }}