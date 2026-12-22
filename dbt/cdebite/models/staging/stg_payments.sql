SELECT
    payment_id::VARCHAR AS payment_id,
    order_id::VARCHAR AS order_id,
    LOWER(TRIM(payment_method)) AS payment_method,
    LOWER(TRIM(payment_status)) AS payment_status,
    amount::NUMBER(10, 2) AS amount,
    UPPER(TRIM(currency)) AS currency,
    NULLIF(TRIM(provider_txn_ref), '') AS provider_txn_ref,
    attempt_number::INTEGER AS attempt_number,
    created_at::TIMESTAMP_TZ AS created_at,
    updated_at::TIMESTAMP_TZ AS updated_at

FROM {{ source('raw', 'payments') }}