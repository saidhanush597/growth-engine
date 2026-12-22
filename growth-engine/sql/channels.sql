SELECT channel,
       COUNT(*) AS signups,
       ROUND(100.0 * AVG(activated), 1) AS activation_pct,
       SUM(paid) AS payers,
       ROUND(100.0 * AVG(paid), 2) AS paid_pct
FROM users GROUP BY channel ORDER BY activation_pct DESC;
