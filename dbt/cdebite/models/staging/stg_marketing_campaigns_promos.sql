SELECT
    TRIM(campaign_promo_id) AS campaign_promo_id,
    TRIM(campaign_name) AS campaign_name,
    NULLIF(UPPER(TRIM(promo_code)), '') AS promo_code,
    LOWER(TRIM(discount_type)) AS discount_type,
    NULLIF(TRIM(discount_value), '')::NUMBER(10, 2) AS discount_value,
    NULLIF(TRIM(min_order_subtotal), '')::NUMBER(10, 2) AS min_order_subtotal,
    NULLIF(TRIM(start_date), '')::DATE AS start_date,
    NULLIF(TRIM(end_date), '')::DATE AS end_date,
    INITCAP(TRIM(target_city)) AS target_city

FROM {{ source('raw', 'marketing_campaigns_promos') }}