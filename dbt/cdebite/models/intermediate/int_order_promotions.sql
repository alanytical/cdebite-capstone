SELECT
    orders.order_id,
    promos.campaign_promo_id,
    promos.campaign_name,
    promos.discount_type,
    promos.discount_value,
    promos.min_order_subtotal,

    CASE
        WHEN promos.campaign_promo_id IS NOT NULL THEN 1
        ELSE 0
    END AS is_promotion_matched

FROM {{ ref('stg_orders') }} AS orders

LEFT JOIN {{ ref('stg_restaurants') }} AS restaurants
    ON orders.restaurant_id = restaurants.restaurant_id

LEFT JOIN {{ ref('stg_marketing_campaigns_promos') }} AS promos
    ON orders.promo_code = promos.promo_code

    AND orders.placed_at::DATE >= promos.start_date

    AND orders.placed_at::DATE <= promos.end_date

    AND restaurants.city = promos.target_city

QUALIFY ROW_NUMBER() OVER (
    PARTITION BY orders.order_id
    ORDER BY
        promos.start_date DESC NULLS LAST,
        promos.campaign_promo_id DESC
) = 1