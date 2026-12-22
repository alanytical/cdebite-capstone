SELECT
    order_id,
    COUNT(*) AS support_ticket_count,

    SUM(
        CASE
            WHEN status = 'approved' THEN 1
            ELSE 0
        END
    ) AS approved_refund_count,

    SUM(
        CASE
            WHEN status = 'approved' THEN refund_amount
            ELSE 0
        END
    ) AS approved_refund_amount

FROM {{ ref('stg_support_refunds_disputes') }}

WHERE order_id IS NOT NULL

GROUP BY order_id