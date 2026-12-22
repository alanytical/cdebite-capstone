SELECT
    -- Order identifiers
    orders.order_id,
    orders.user_id,
    orders.restaurant_id,
    orders.courier_id,

    -- Order information
    orders.placed_at,
    orders.placed_at::DATE AS order_date,
    orders.order_status,
    orders.promo_code,

    -- Order financial amounts
    orders.subtotal_amount,
    orders.delivery_fee,
    orders.discount_amount,
    orders.total_amount,

    -- Order item metrics
    COALESCE(items.order_item_count, 0) AS order_item_count,
    COALESCE(items.total_quantity, 0) AS total_quantity,
    items.items_subtotal,

    -- Payment metrics
    COALESCE(payments.payment_attempt_count, 0) AS payment_attempt_count,
    COALESCE(payments.payment_currency_count, 0) AS payment_currency_count,
    payments.latest_payment_update,

    -- Support and refund metrics
    COALESCE(refunds.support_ticket_count, 0) AS support_ticket_count,
    COALESCE(refunds.approved_refund_count, 0) AS approved_refund_count,

    CASE
        WHEN refunds.order_id IS NULL THEN 0
        ELSE refunds.approved_refund_amount
    END AS approved_refund_amount,

    -- Delivery performance
    delivery.preparation_wait_mins,
    delivery.preparation_to_pickup_mins,
    delivery.delivery_travel_mins,
    delivery.total_delivery_mins,
    delivery.time_to_cancel_mins,
    delivery.is_delivered,
    delivery.is_cancelled,

    -- Commission information
    commissions.contract_id,
    commissions.commission_pct,

    -- Marketing information
    promotions.campaign_promo_id,
    promotions.campaign_name,
    promotions.discount_type,
    promotions.discount_value,
    promotions.is_promotion_matched

FROM {{ ref('stg_orders') }} AS orders

LEFT JOIN {{ ref('int_order_items_summary') }} AS items
    ON orders.order_id = items.order_id

LEFT JOIN {{ ref('int_order_payments_summary') }} AS payments
    ON orders.order_id = payments.order_id

LEFT JOIN {{ ref('int_order_refunds_summary') }} AS refunds
    ON orders.order_id = refunds.order_id

LEFT JOIN {{ ref('int_order_delivery_metrics') }} AS delivery
    ON orders.order_id = delivery.order_id

LEFT JOIN {{ ref('int_order_commissions') }} AS commissions
    ON orders.order_id = commissions.order_id

LEFT JOIN {{ ref('int_order_promotions') }} AS promotions
    ON orders.order_id = promotions.order_id