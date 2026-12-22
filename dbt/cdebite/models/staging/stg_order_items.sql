SELECT
    order_item_id::VARCHAR AS order_item_id,
    order_id::VARCHAR AS order_id,
    TRIM(item_name) AS item_name,
    NULLIF(LOWER(TRIM(item_category)), '') AS item_category,
    quantity::INTEGER AS quantity,
    unit_price::NUMBER(10, 2) AS unit_price,
    line_total::NUMBER(10, 2) AS line_total,
    created_at::TIMESTAMP_TZ AS created_at

FROM {{ source('raw', 'order_items') }}