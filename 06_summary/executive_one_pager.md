# Executive One-Pager

## Decision requested
Approve a controlled pilot of pre-call customer prioritization for term-deposit telemarketing, subject to Compliance approval, data eligibility checks and a randomized business-as-usual control.

## Why now
The supplied campaign data contains 45,211 observations with an 11.70% overall conversion rate. The current problem is not only prediction; it is allocating limited agent capacity while protecting customers and creating an auditable decision trail.

## Evidence
- Prior campaign success segment: 64.73% conversion vs 9.16% for unknown prior outcome.
- First contact in campaign: 14.60% vs 5.81% for 6+ contacts.
- Offline Logistic Regression benchmark, evaluated on the last 30% of source rows: top 30% precision 45.66%, capture 53.87%, lift 1.80x against the 25.43% holdout rate.

## Recommended MVP
1. Eligibility and suppression gate.
2. Pre-call feature snapshot and leakage control.
3. Score + priority band + reason codes + version/timestamp.
4. Capacity-aware queue.
5. Outcome/opt-out/complaint capture.
6. KPI, fairness, drift and rollback monitoring.

## Success / guardrails
Primary: treatment conversion vs randomized control. Secondary: calls per conversion and agent productivity. Guardrails: opt-out, complaint, hard-stop violations, fairness slices, data freshness and override rate.

## What is not claimed
The offline result is not a guaranteed uplift, not an ROI calculation and not evidence for current Vietnamese banking customers. Cost, value, consent and legal requirements require stakeholder validation.

## Traceability
See [BRD](../04_requirements/BRD.md), [User Stories](../04_requirements/user_stories.md), [RTM](../04_requirements/RTM.md) and [Risk Log](risk_and_decisions.md).
