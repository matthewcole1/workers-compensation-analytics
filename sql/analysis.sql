SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT claim_identifier) AS unique_claims,
    COUNT(assembly_lag_days) AS valid_lag_records
FROM clean_claims;

SELECT
    SUBSTR(assembly_date, 1, 7) AS assembly_month,
    COUNT(*) AS total_claims,
    ROUND(AVG(assembly_lag_days), 2) AS avg_lag_days
FROM clean_claims
GROUP BY assembly_month
ORDER BY assembly_month;

SELECT
    claim_injury_type,
    COUNT(*) AS total_claims,
    SUM(
        CASE
            WHEN average_weekly_wage = 0 THEN 1
            ELSE 0
        END
    ) AS zero_wage_count,
    ROUND(
        100.0 * SUM(
            CASE
                WHEN average_weekly_wage = 0 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS zero_wage_percentage
FROM clean_claims
GROUP BY claim_injury_type
ORDER BY zero_wage_percentage DESC;