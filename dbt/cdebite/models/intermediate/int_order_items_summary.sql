SELECT
    order_id,
    COUNT(*) AS order_item_count,
    SUM(quantity) AS total_quantity,
    SUM(line_total) AS items_subtotal

FROM {{ ref('stg_order_items') }}

GROUP BY order_id