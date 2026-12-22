SELECT
    user_id::VARCHAR AS user_id,
    TRIM(full_name) AS full_name,
    LOWER(TRIM(email)) AS email,
    NULLIF(TRIM(phone_number), '') AS phone_number,
    INITCAP(TRIM(city)) AS city,
    signup_at::TIMESTAMP_TZ AS signup_at,
    LOWER(TRIM(account_status)) AS account_status,
    updated_at::TIMESTAMP_TZ AS updated_at

FROM {{ source('raw', 'users') }}