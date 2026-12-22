SELECT
    TRIM(ticket_id) AS ticket_id,
    NULLIF(LOWER(LTRIM(TRIM(order_id), '#')), '') AS order_id,
    LOWER(TRIM(reason)) AS reason,
    NULLIF(TRIM(refund_amount), '')::NUMBER(10, 2) AS refund_amount,
    LOWER(TRIM(status)) AS status,
    NULLIF(TRIM(created_at), '')::TIMESTAMP_NTZ AS created_at

FROM {{ source('raw', 'support_refunds_disputes') }}