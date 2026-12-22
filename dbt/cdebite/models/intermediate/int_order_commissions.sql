SELECT
    orders.order_id,
    contracts.contract_id,
    contracts.commission_pct,
    contracts.effective_from,
    contracts.effective_to

FROM {{ ref('stg_orders') }} AS orders

LEFT JOIN {{ ref('stg_restaurant_commission_contracts') }} AS contracts

    ON orders.restaurant_id = contracts.restaurant_id

    AND orders.placed_at::DATE >= contracts.effective_from

    AND (
        orders.placed_at::DATE <= contracts.effective_to
        OR contracts.effective_to IS NULL
    )

QUALIFY ROW_NUMBER() OVER (
    PARTITION BY orders.order_id
    ORDER BY
        contracts.effective_from DESC NULLS LAST,
        contracts.contract_id DESC
) = 1