SELECT
    order_id,
    COUNT(*) AS payment_attempt_count,
    COUNT(DISTINCT currency) AS payment_currency_count,
    MAX(updated_at) AS latest_payment_update

FROM {{ ref('stg_payments') }}

GROUP BY order_id