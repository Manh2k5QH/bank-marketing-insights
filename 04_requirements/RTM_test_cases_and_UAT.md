# RTM Test Cases & UAT Checklist

## Canonical 17-case registry

This is the single test-ID registry for the RTM, stories and backlog. TC-13 = fairness; TC-14 = observability; TC-15 = security/privacy. Earlier RTM assignments of TC-13/14/15 to other meanings are superseded. Scenario descriptions are specifications, not generated customer data or execution evidence.

| ID | Requirement / rule | Scenario and expected result | Execution status |
|---|---|---|---|
| TC-01 | FR-01; NFR-01/02 | Missing columns, duplicate production IDs, invalid schema or stale batch are rejected/quarantined with reasons and counts. Validate campaign cut-off readiness and 95% scoring-batch completion against an IT-approved SLA under an agreed workload; capture timings. SLA/workload approval required. | CRM: Defined / Not Executed |
| TC-02 | FR-02; BR-01/02/03/06 | Missing consent, suppression or exceeded cross-campaign cap excludes contact and logs the rule. Change consent/suppression/cap after reservation: immediately-before-dial recheck denies contact. Stale/unavailable eligibility fails closed. Score/override cannot bypass a hard stop. | CRM: Defined / Not Executed |
| TC-03 | FR-03; BR-04/05 | Reject late or missing feature timestamps. Reject each of duration, campaign, contact, day, month as offline predictors and reject y/derived labels in predictor input; keep labels separate for fitting/evaluation. A separately approved scheduled-value contract does not change the offline exclusion. | CRM: Defined / Not Executed; offline allowlist inspected only |
| TC-04 | FR-04; NFR-06; BR-07 | Valid snapshot returns score, band, model version, scored_at and up to three permitted reason codes. Verify stable reason meanings with users; prohibit disclosure of restricted information. | CRM: Defined / Not Executed |
| TC-05 | FR-05; BR-03/06/12 | Hard stops and cross-campaign caps precede ranking/capacity; equal scores use a documented stable customer/campaign key. Repeated runs with the same ordered input and versions return the same eligible queue. | CRM: Defined / Not Executed |
| TC-06 | FR-06; NFR-03; BR-12 | Only permitted fields display. Two simultaneous requests for one customer across active queues yield exactly one atomic reservation; the other cannot dial that customer. Unauthorized access denied; expired/released reservations follow an approved policy without duplicate active ownership. Recheck eligibility as in TC-02. | CRM: Defined / Not Executed |
| TC-07 | FR-07; BR-09/10/11 | Callback requires next action; complaint triggers escalation and removal pending review. Opt-out immediately blocks outbound contact across queues and persists a retriable suppression event. Replay/concurrently deliver the same event and deliver an older eligibility event later: no duplicate effects or restored eligibility. Interrupted delivery leaves a durable retry/audit record. | CRM: Defined / Not Executed |
| TC-08 | FR-07/08; BR-06/08 | Agent override denied; authorized supervisor override records actor, reason, before/after and timestamp. No override may bypass hard stops. Supervisor can inspect queue age, capacity and overrides. | CRM: Defined / Not Executed |
| TC-09 | FR-09; NFR-05; BR-07 | Authorized audit search returns immutable snapshot reference/order, feature/preprocessing/model/rule/code/dependency versions, score/rank, rule outcome, actor and timestamps; missing required fields fail. Unauthorized search denied. | CRM: Defined / Not Executed |
| TC-10 | FR-08/10; BR-14/15 | Treatment/control assignment remains immutable. Dashboard shows both populations, numerator/denominator, period, freshness, conversion, calls per conversion, capacity and uncertainty; match a pre-registered metric definition. Offline lift alone cannot pass causal acceptance. | CRM: Defined / Not Executed |
| TC-11 | FR-11; BR-16 | Approved critical trigger stops new scoring, activates BAU queue while retaining consent/suppression/caps, marks campaign state and logs rollback. Check safe handling of already-reserved work. | CRM: Defined / Not Executed |
| TC-12 | FR-12; NFR-05; BR-07/12 | Replay identical immutable input, row order and snapshot time with the same feature/preprocessing/model/rule/code/dependency versions and seeds. Scores meet a declared numerical tolerance and ranks/ties match exactly. Changed input/order/version is a new run; unexplained differences fail. | CRM: Defined / Not Executed |
| TC-13 | FR-10; NFR-07 | Risk-approved fairness slices show volume, metric differences, threshold and review status, including small/absent groups. Group definitions and thresholds require approval; UCI analysis is not fairness clearance. | CRM: Defined / Not Executed |
| TC-14 | FR-10; NFR-08; BR-16 | Schema, freshness, drift, target-rate or complaint guardrail breach emits an alert with metric, threshold, segment/time, escalation owner and runbook action. Validate alert delivery and rollback escalation. Approved thresholds/runbook required. | CRM: Defined / Not Executed |
| TC-15 | NFR-03/04 | Exercise role allow/deny matrix, field masking/minimization, encryption in transit/at rest, secret handling and least privilege. Verify retention expiry/deletion under the approved policy and protected audit access. Policy and security-environment evidence required. | CRM: Defined / Not Executed |
| TC-16 | FR-13; BR-15 | Reconcile real bank-full.csv with fact_campaign.csv: 45,211 records, 5,289 subscriptions, fixed whole-source baseline 11.70%; prior outcome success is 978/1,511. Desktop: filter/clear segments, verify fixed baseline, record denominator/sample size and month-of-year ordering. Source-row IDs represent records, not unique customers. | Portfolio: analytically verified; representative Desktop checks completed; full UAT remains partial, no sign-off |
| TC-17 | FR-14; BR-15 | Reconcile model_comparison.csv at Logistic Regression / 30%: 4,069 selected, 45.66% precision, 53.87% capture, 1.80x lift against 25.43% holdout baseline. Desktop: historical slicers leave disconnected benchmark unchanged; clearing model/Top-K to All retains native LR/30% default cards; explicit multi-model or multi-Top-K selections blank single-point cards. Raw Benchmark measures require one model x top_k row and may blank at All. | Portfolio: analytically verified and DAX inspected; representative Desktop checks completed; full UAT remains partial, no sign-off |

## Evidence and sign-off

Analytical verification means source/artifact reconciliation; DAX inspection confirms the declared measure contract, not native interaction execution. TC-16/17 still require Desktop evidence for every interaction, including cross-filtering, reset, All/default and explicit multi-selection. CRM TC-01-15 remain Defined / Not Executed even where offline artifacts support design choices. No live CRM, regulatory compliance or pilot success is claimed.

For each execution record: test ID and subscenario, named owner/executor, date, environment/build, source snapshot/hash and input order, code/model/rule/dependency versions, actual result, evidence path, disposition and approver. Do not mark an entire case Passed when only an analytical subscenario is verified.

## Proposed CRM UAT sign-off checklist

- [ ] Business owner confirms conversion definition, campaign grain and production identifiers.
- [ ] Compliance approves consent, suppression, retention, permitted fields and recheck freshness policy.
- [ ] IT approves availability/performance SLA, workload, reservation expiry/release and security controls.
- [ ] Data owner confirms timestamped feature availability and target/predictor separation.
- [ ] Telesales manager confirms cross-campaign caps and callback workflow.
- [ ] Agent completes concurrent queue reservation, pre-dial recheck and idempotent opt-out scenarios.
- [ ] Product owner verifies rollback to BAU with hard stops retained.
- [ ] Analytics registers treatment/control assignment, fairness groups, thresholds and stopping rules.
- [ ] Every Must requirement has executed evidence and approvals attached to the RTM.

All checkboxes remain open; stakeholder role names do not constitute approval.
