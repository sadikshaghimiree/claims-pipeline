-- 1. Total paid amount and claim count by diagnosis
SELECT diagnosis_code,
       COUNT(*) AS claim_count,
       ROUND(SUM(claim_amount), 2) AS total_amount
FROM claims_clean
WHERE status = 'PAID'
GROUP BY diagnosis_code
ORDER BY total_amount DESC;

-- 2. Top 5 providers by total claim amount
SELECT provider_id,
       COUNT(*) AS claim_count,
       ROUND(SUM(claim_amount), 2) AS total_amount
FROM claims_clean
GROUP BY provider_id
ORDER BY total_amount DESC
LIMIT 5;

-- 3. Monthly claim trend
SELECT SUBSTR(service_date, 1, 7) AS month,
       COUNT(*) AS claim_count,
       ROUND(AVG(claim_amount), 2) AS avg_amount
FROM claims_clean
GROUP BY month
ORDER BY month;