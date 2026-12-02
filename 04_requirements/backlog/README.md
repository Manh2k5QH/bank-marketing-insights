# Backlog handoff

`jira_trello_backlog.csv` is a Jira/Trello-ready backlog template. Import it as CSV or recreate the issues manually.

## Suggested workflow

- **To Do:** approved but not started.
- **In Progress:** actively being designed or built.
- **Review:** awaiting Business, Data, Risk, or Compliance review.
- **Done:** acceptance criteria and evidence are complete.

Every Must story should link to its requirement in the RTM and to a UAT test case before it is moved to Done.


## Delivery and evidence boundary

US-01-12 and E-01-05 describe the proposed CRM MVP, not deployed features. Their execution evidence is **Defined / Not Executed**; workflow To Do is not a test pass. US-13/14 describe the implemented real-UCI portfolio: **analytically verified; representative Desktop checks completed; full UAT remains partial**, so their workflow is Review rather than Done. Story-point blanks for added rows are unestimated, not zero effort.

The CSV includes all US-01-14 and explicit requirement/test links. Test meanings come only from the [canonical 17-case registry](../RTM_test_cases_and_UAT.md): TC-13 fairness, TC-14 observability, TC-15 security/privacy. Epics inherit acceptance and test links from child stories. Security, retention, SLA, fairness thresholds and production identity/timestamp contracts require approved policies and executed evidence before CRM acceptance.

Do not close portfolio stories on figures alone: verify native All/default LR30 cards, explicit multi-selection blanking, historical-filter isolation, baseline behavior and reset/month order in Desktop. No synthetic records, finance modules or claimed FP&A/compliance evidence are part of this backlog.
