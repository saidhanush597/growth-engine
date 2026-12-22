-- Monthly cohort retention (%)
SELECT substr(signup_date, 1, 7) AS cohort,
       COUNT(*) AS users,
       ROUND(100.0 * AVG(active_m1), 1) AS m1,
       ROUND(100.0 * AVG(active_m2), 1) AS m2,
       ROUND(100.0 * AVG(active_m3), 1) AS m3
FROM users GROUP BY cohort ORDER BY cohort;
