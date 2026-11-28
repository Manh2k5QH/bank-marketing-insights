# Data Analysis & KPI Sheet

## Dataset profile
| Metric | Value |
|---|---:|
| Records | 45,211 |
| Positive (`y=yes`) | 5,289 |
| Negative (`y=no`) | 39,922 |
| Overall conversion | 11.70% |
| Input variables | 16 |
| `unknown` in contact | 13,020 (28.80%) |
| `unknown` in education | 1,857 (4.11%) |

## KPI definitions
| KPI | Definition | Grain | Decision use |
|---|---|---|---|
| UCI subscription rate | y=yes records / source records | UCI snapshot | observed outcome |
| Pilot ITT conversion | converted within window / eligible randomized customers | assignment cohort × arm | primary pilot outcome |
| Contact rate | connected attempts / attempted calls | queue/agent | diagnose reachability |
| Recorded attempts per subscription | SUM(campaign) / y=yes records | UCI snapshot | descriptive volume proxy |
| Pilot calls per conversion | logged attempts / assigned conversions | cohort × arm | productivity |
| Precision@K | conversions in top-K / holdout records in top-K | scoring batch | queue quality |
| Capture@K | positive outcomes in top-K / all positive holdout outcomes | scoring batch | coverage |
| Lift@K | Precision@K / holdout subscription rate | scoring batch | prioritization value |
| Opt-out rate | opt-outs / connected contacts | campaign | customer impact |
| Complaint rate | complaints / connected contacts | campaign | control metric |

**Cost note:** cost per acquisition and ROI are not calculable from supplied data. They require approved assumptions for cost per attempt, agent time, and value per deposit.

## Evidence-based segment table
| Segment | N | Conversion |
|---|---:|---:|
| `poutcome=success` | 1,511 | 64.73% |
| `poutcome=unknown` | 36,959 | 9.16% |
| `campaign=1` | 17,544 | 14.60% |
| `campaign>=6` | 4,355 | 5.81% |
| `job=student` | 938 | 28.68% |
| `job=retired` | 2,264 | 22.79% |
| `housing=no` | 20,081 | 16.70% |
| `housing=yes` | 25,130 | 7.70% |

Segment rates are descriptive associations, not causal effects and not automatic eligibility rules.

## Data quality and governance checks
- Parse semicolon delimiter and UTF-8 BOM safely.
- Reconcile row count and target totals before every report refresh.
- Treat `unknown` as an explicit category initially; do not silently impute it to a business value.
- Verify that every feature is available at `scored_at` and has a source timestamp.
- Monitor population stability and target rate by campaign/time period.
- Remove or quarantine post-call fields, especially `duration`, from pre-call scoring.

Contact, opt-out and complaint rates require event-level CRM data. `unknown` channel measures missing channel classification.
