SELECT
    event_timestamp::DATE AS event_date,
    city,
    device_platform,

    COUNT(*) AS total_events,
    COUNT(DISTINCT session_id) AS total_sessions,
    COUNT(DISTINCT user_id) AS active_users,
    COUNT(DISTINCT order_id) AS referenced_orders

FROM {{ ref('stg_app_events') }}

GROUP BY
    event_timestamp::DATE,
    city,
    device_platform