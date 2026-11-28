-- Bank Telemarketing Optimization: DuckDB/standard SQL views
-- Run from the repository root after loading data/bank-full.csv as bank_campaign.
-- Example DuckDB load:
-- CREATE OR REPLACE TABLE bank_campaign AS
-- SELECT * FROM read_csv('data/bank-full.csv', delim=';', header=true, all_varchar=true);

-- 01. Typed staging view. Keep duration for descriptive analysis only.
CREATE OR REPLACE VIEW stg_bank_campaign AS
SELECT
    CAST(age AS INTEGER) AS age,
    job,
    marital,
    education,
    "default" AS has_default,
    CAST(balance AS DECIMAL(18,2)) AS balance,
    housing,
    loan,
    contact,
    CAST(day AS INTEGER) AS contact_day,
    month AS contact_month,
    CAST(duration AS INTEGER) AS duration_seconds,
    CAST(campaign AS INTEGER) AS campaign_contacts,
    CAST(pdays AS INTEGER) AS days_since_previous_contact,
    CAST(previous AS INTEGER) AS previous_contacts,
    poutcome AS previous_outcome,
    y AS subscribed,
    CASE WHEN y = 'yes' THEN 1 WHEN y = 'no' THEN 0 END AS conversion_flag
FROM bank_campaign;

-- 02. Descriptive reporting attributes.
-- duration_seconds is deliberately excluded from this view.
CREATE OR REPLACE VIEW mart_campaign_analysis AS
SELECT
    age, job, marital, education, has_default, balance, housing, loan,
    contact, contact_day, contact_month, campaign_contacts,
    days_since_previous_contact, previous_contacts, previous_outcome,
    subscribed, conversion_flag,
    CASE
        WHEN age < 30 THEN '<30'
        WHEN age < 40 THEN '30-39'
        WHEN age < 50 THEN '40-49'
        WHEN age < 60 THEN '50-59'
        ELSE '60+'
    END AS age_band,
    CASE
        WHEN balance < 0 THEN '<0'
        WHEN balance < 1000 THEN '0-999'
        WHEN balance < 5000 THEN '1000-4999'
        ELSE '5000+'
    END AS balance_band,
    CASE
        WHEN campaign_contacts = 1 THEN '1'
        WHEN campaign_contacts = 2 THEN '2'
        WHEN campaign_contacts = 3 THEN '3'
        WHEN campaign_contacts <= 5 THEN '4-5'
        ELSE '6+'
    END AS campaign_band,
    CASE
        WHEN days_since_previous_contact = -1 THEN 'not_previously_contacted'
        ELSE 'previously_contacted'
    END AS prior_contact_status
FROM stg_bank_campaign;

-- 03. Overall KPI view.
CREATE OR REPLACE VIEW mart_campaign_kpis AS
SELECT
    COUNT(*) AS total_records,
    SUM(conversion_flag) AS conversions,
    AVG(conversion_flag) AS conversion_rate,
    SUM(campaign_contacts) AS total_call_attempts,
    SUM(campaign_contacts) / NULLIF(SUM(conversion_flag), 0) AS calls_per_conversion
FROM mart_campaign_analysis;

-- 04. Reusable segment KPI view.
CREATE OR REPLACE VIEW mart_segment_kpis AS
SELECT 'job' AS dimension, job AS segment, COUNT(*) AS records,
       SUM(conversion_flag) AS conversions, AVG(conversion_flag) AS conversion_rate
FROM mart_campaign_analysis GROUP BY job
UNION ALL
SELECT 'education', education, COUNT(*), SUM(conversion_flag), AVG(conversion_flag)
FROM mart_campaign_analysis GROUP BY education
UNION ALL
SELECT 'contact', contact, COUNT(*), SUM(conversion_flag), AVG(conversion_flag)
FROM mart_campaign_analysis GROUP BY contact
UNION ALL
SELECT 'previous_outcome', previous_outcome, COUNT(*), SUM(conversion_flag), AVG(conversion_flag)
FROM mart_campaign_analysis GROUP BY previous_outcome
UNION ALL
SELECT 'campaign_band', campaign_band, COUNT(*), SUM(conversion_flag), AVG(conversion_flag)
FROM mart_campaign_analysis GROUP BY campaign_band;

-- 05. Data-quality checks.
CREATE OR REPLACE VIEW qa_campaign_checks AS
SELECT 'row_count' AS check_name, COUNT(*)::VARCHAR AS check_value,
       CASE WHEN COUNT(*) = 45211 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM stg_bank_campaign
UNION ALL
SELECT 'positive_count', SUM(conversion_flag)::VARCHAR,
       CASE WHEN SUM(conversion_flag) = 5289 THEN 'PASS' ELSE 'REVIEW' END
FROM stg_bank_campaign
UNION ALL
SELECT 'null_age', COUNT(*)::VARCHAR,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM stg_bank_campaign WHERE age IS NULL
UNION ALL
SELECT 'invalid_source_domain', COUNT(*)::VARCHAR,
       CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'FAIL' END
FROM stg_bank_campaign
WHERE conversion_flag IS NULL OR campaign_contacts IS NULL OR campaign_contacts < 1
   OR days_since_previous_contact IS NULL OR days_since_previous_contact < -1
   OR duration_seconds IS NULL OR duration_seconds < 0;
