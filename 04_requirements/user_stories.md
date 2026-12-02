# User Stories & Acceptance Criteria

## Proposed CRM MVP stories (US-01-12)

All CRM acceptance criteria are Defined / Not Executed; UCI does not supply live CRM identities, consent records or operational evidence.

### US-01 — Import eligible list
**As a** Campaign Manager, **I want** to upload/receive an eligible campaign list, **so that** scoring runs on the intended population.

**AC:** Given a valid campaign file, when ingestion completes, then row count, schema, freshness and duplicate checks are shown; invalid records are quarantined with reasons.

### US-02 — Enforce consent and suppression
**As a** Compliance Officer, **I want** hard-stop checks before queue creation, **so that** prohibited customers are not contacted.

**AC:** Given a customer on suppression/do-not-call or without required consent, when queue generation runs, then the customer is excluded and the rule ID is logged. Recheck current consent, suppression and frequency caps immediately before dialing; stale/unknown eligibility denies contact.

### US-03 — Prevent leakage
**As a** Data Analyst, **I want** feature snapshots tied to `as_of_timestamp`, **so that** scoring uses only pre-call information.

**AC:** Given a feature with event time after scoring time, when validation runs, then the record/feature is rejected and reported; all five terminal-contact predictors (`duration`, `campaign`, `contact`, `day`, `month`) are excluded from the offline input contract; `y` and derived labels remain separate targets. Reject missing timestamps. Accept scheduled values only through a separately approved CRM feature contract.

### US-04 — Generate score and reason codes
**As a** Supervisor, **I want** score, band and reason codes, **so that** I can understand prioritization.

**AC:** Given a valid snapshot, when scoring succeeds, then score, band, model version, scored_at and up to three permitted reason codes are returned.

### US-05 — Create prioritized queue
**As a** Telesales Manager, **I want** queue ordering to combine score and operational rules, **so that** agents call high-priority eligible customers first.

**AC:** Given scored customers, when queue generation runs, then hard-stop rules are applied first, frequency caps second, and ranking/capacity rules third; ties are deterministic.

### US-06 — Work a queue
**As an** Agent, **I want** to see next best eligible customer and relevant reason codes, **so that** I can make a prepared call.

**AC:** Given an active queue, when the agent opens the next item, then only permitted fields appear and the customer is reserved atomically to one agent. A second simultaneous request cannot reserve the same customer. Reservation uniqueness applies across active queues. Recheck consent, suppression and cross-campaign caps immediately before outbound contact; deny dialing on stale/unknown or changed eligibility.

### US-07 — Capture outcome
**As an** Agent, **I want** to record call outcome, opt-out, complaint and next action, **so that** campaign performance and safeguards are reliable.

**AC:** Given a completed call, when the agent saves, then mandatory outcome fields validate; opt-out blocks new outbound contacts immediately and emits a persisted, retriable, idempotent suppression event; duplicate/reordered delivery never re-enables contact or duplicates effects; next action is required for callback outcomes.

### US-08 — Override with reason
**As a** Supervisor, **I want** controlled override, **so that** operational exceptions are possible without losing accountability.

**AC:** Given override permission, when a user changes priority, then reason, actor, before/after values and timestamp are stored; unauthorized users cannot override.

### US-09 — Monitor KPIs
**As a** Sales Director, **I want** conversion, calls per conversion and capacity metrics by treatment/control, **so that** I can decide whether to scale.

**AC:** Given a selected campaign period, when dashboard loads, then KPI definitions, numerator/denominator, data freshness and confidence interval/uncertainty note are visible, along with queue aging, capacity and authorized override history.

### US-10 — Monitor safeguards
**As a** Compliance Officer, **I want** opt-out, complaint, frequency violation and fairness monitoring, **so that** harmful outcomes are detected early.

**AC:** Given a guardrail breach, when monitoring runs, then an alert includes metric, threshold, segment, time and escalation owner.

### US-11 — Audit scoring
**As an** Auditor, **I want** to reconstruct a scoring decision, **so that** an investigation is possible.

**AC:** Given customer/campaign ID and timestamp, when audit search runs, then immutable input snapshot reference and input order, feature/preprocessing/model/rule/code/dependency versions, outcome, actor and timestamps are returned subject to RBAC. Replay with the same input, order and versions reproduces scores and deterministic ranks within a declared numerical tolerance; unexplained differences fail acceptance.

### US-12 — Roll back
**As a** Product Owner, **I want** to disable scoring and return to BAU queue, **so that** service continues after a critical issue.

**AC:** Given an approved rollback trigger, when rollback is activated, then new scoring stops, BAU queue is enabled, active campaign state is marked, and an audit event is created.

## Phase 2 candidates
- Champion/challenger model management.
- Agent feedback loop and reason-code usefulness rating.
- Capacity-aware optimization by skill/time zone.
- Automated drift and calibration reports.

## Portfolio reporting stories

### US-13 — Reconcile and explain historical performance
**As a** Sales Director, **I want** the overall outcome and segment rates with denominator and sample size, **so that** I can choose hypotheses to test.

**AC:** Given the reference CSV, the unfiltered report shows 45,211 records and 5,289 subscriptions. When selecting prior outcome success, the segment shows 978/1,511 with the portfolio baseline unchanged. Month means month-of-year.

### US-14 — Compare ranking performance at equal capacity
**As a** Telesales Manager, **I want** lift and capture by model and capacity, **so that** I can propose a pilot capacity.

**AC:** At Logistic Regression / 30%, the report shows 4,069 selected, 45.66% precision, 53.87% capture and 1.80× lift against the 25.43% holdout rate. Native default `Card Selected`, `Card Precision`, `Card Lift` and `Captured outcomes` use Logistic Regression / 30% when the corresponding model/Top-K slicer is unfiltered (All), so clearing to All does not blank these cards. Explicit multi-model or multi-Top-K selections blank single-point cards. Raw `Benchmark` measures require one model x top_k row and may be blank at All. Analytical checks do not constitute Desktop interaction sign-off. Historical slicers do not change benchmark results.
