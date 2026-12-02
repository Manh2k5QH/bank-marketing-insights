-- Offline candidate predictors. Supply labels separately when fitting.
-- Production requires timestamped feature availability for each field.
CREATE OR REPLACE VIEW mart_model_features AS
SELECT age, job, marital, education, has_default AS "default", balance, housing, loan,
       days_since_previous_contact AS pdays, previous_contacts AS previous, previous_outcome AS poutcome
FROM stg_bank_campaign;
