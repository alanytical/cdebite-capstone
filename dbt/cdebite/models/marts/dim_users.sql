SELECT
    user_id,
    city,
    signup_at,
    signup_at::DATE AS signup_date,
    account_status,
    updated_at

FROM {{ ref('stg_users') }}