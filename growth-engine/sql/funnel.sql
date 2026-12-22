-- Users reaching each stage. Payment and referral are not strictly sequential.
SELECT COUNT(*) AS signups,
       SUM(activated) AS activated,
       SUM(active_m1) AS retained_m1,
       SUM(paid) AS paid,
       SUM(referred) AS referred
FROM users;
