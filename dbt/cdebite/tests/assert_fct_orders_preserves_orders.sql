SELECT
    staging.order_id AS staging_order_id,
    facts.order_id AS fact_order_id

FROM {{ ref('stg_orders') }} AS staging

FULL OUTER JOIN {{ ref('fct_orders') }} AS facts
    ON staging.order_id = facts.order_id

WHERE staging.order_id IS NULL
    OR facts.order_id IS NULL