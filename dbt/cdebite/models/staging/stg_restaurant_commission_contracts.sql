SELECT
    TRIM(contract_id) AS contract_id,
    TRIM(restaurant_id) AS restaurant_id,
    TRIM(restaurant_name) AS restaurant_name,
    NULLIF(TRIM(commission_pct), '')::NUMBER(10, 4) AS commission_pct,
    NULLIF(TRIM(onboarding_fee), '')::NUMBER(10, 2) AS onboarding_fee,
    NULLIF(TRIM(effective_from), '')::DATE AS effective_from,
    NULLIF(TRIM(effective_to), '')::DATE AS effective_to

FROM {{ source('raw', 'restaurant_commission_contracts') }}