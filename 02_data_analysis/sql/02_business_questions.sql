-- Business questions answered with SQL

-- Q1. What is the overall conversion rate?
SELECT COUNT(*) AS records,
       SUM(conversion_flag) AS conversions,
       AVG(conversion_flag) AS conversion_rate
FROM mart_campaign_analysis;

-- Q2. Which previous campaign outcomes have the strongest association?
SELECT previous_outcome, COUNT(*) AS records,
       SUM(conversion_flag) AS conversions,
       ROUND(AVG(conversion_flag), 4) AS conversion_rate
FROM mart_campaign_analysis
GROUP BY previous_outcome
ORDER BY conversion_rate DESC, previous_outcome;

-- Q3. Does repeated calling correlate with lower conversion?
SELECT campaign_band, COUNT(*) AS records,
       SUM(conversion_flag) AS conversions,
       ROUND(AVG(conversion_flag), 4) AS conversion_rate,
       ROUND(AVG(campaign_contacts), 2) AS avg_attempts
FROM mart_campaign_analysis
GROUP BY campaign_band
ORDER BY CASE campaign_band WHEN '1' THEN 1 WHEN '2' THEN 2 WHEN '3' THEN 3 WHEN '4-5' THEN 4 ELSE 5 END;

-- Q4. Which segments should be investigated before operational rules are proposed?
SELECT dimension, segment, records, conversions,
       ROUND(conversion_rate, 4) AS conversion_rate,
       RANK() OVER (PARTITION BY dimension ORDER BY conversion_rate DESC) AS rate_rank
FROM mart_segment_kpis
WHERE records >= 100
ORDER BY dimension, rate_rank, segment;

-- Q5. Which records would be rejected by a pre-call eligibility rule?
-- This is a QA template; production consent/suppression tables are not in the research dataset.
-- Evaluate consent, suppression, and contact caps using timestamped CRM data.
-- The historical channel category is independent of permission to call.
