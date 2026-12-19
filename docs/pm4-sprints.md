# PM4 sprint evidence
Observed directly from the SSP Jira board and its reports on December 19, 2026 (PM4 administrative status reconciliation). Jira status and scheduling metrics are reported separately from software acceptance-test evidence.

- [Board](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34)
- [Jira velocity report](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/velocity)
- [Jira burndown report](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/burndown?source=overview)

## Velocity

Jira's velocity table records initial commitment and completed estimates at sprint closure. All values below are story points, not work-item counts. The report displayed Sprints 2 and 1 in that order; the table below is sorted by sprint number.

| Sprint | Commitment | Completed | Status |
| --- | ---: | ---: | --- |
| SSP Sprint 1 | 0 | 13 | Closed |
| SSP Sprint 2 | 0 | 12 | Closed |
| SSP Sprint 3 | 0 | 12 | Closed |
| SSP Sprint 4 | 0 | 12 | Closed |
| SSP Sprint 5 | 0 | 0 | Closed |
| SSP Sprint 6 | 12 | 25 | Closed |
| SSP Sprint 7 | 13 | 13 | Closed |
| SSP Sprint 8 | 13 | 13 | Closed |
| SSP Sprint 9 | 13 | 13 | Closed |
| SSP Sprint 10 | 0 | 0 | All 11 assigned points Done outside sprint dates |
| SSP Sprint 11 | 0 | 0 | All 11 assigned points Done outside sprint dates |
| SSP Sprint 12 | 0 | 0 | All 11 assigned points Done outside sprint dates; active at observation |

Jira velocity report total = **113** story points; mean across all 12 displayed rows = **9.42**. Across the nine earlier sprint rows it is **12.56**. Jira reports zero initial commitment in Sprints 1–5; points completed despite zero initial commitment or exceeding commitment are shown as reported, not corrected or inferred. Sprints 10–12 show zero in both velocity columns because their recorded work-item completion dates precede their scheduled sprint dates. Their 33 separately observed Done points must not be added to Jira's in-sprint velocity.

```mermaid
xychart-beta
  title "Jira velocity report: completed story points"
  x-axis [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]
  y-axis "Story points" 0 --> 30
  bar [13,12,12,12,0,25,13,13,13,0,0,0]
```

## Earlier in-window burndown (SSP Sprint 9)

**Scheduled:** 17–24 December 2026. Jira's actual remaining-work line starts at 13 points, drops to zero on December 18 and stays at zero. The ideal guideline reaches zero on December 24. Jira lists every work item completed, no scope changes and no outside-sprint completions.

| Work item | Summary | Story points | Status |
| --- | --- | ---: | --- |
| SSP-50 | FR13.1 Manage Events | 3 | Done |
| SSP-51 | FR13.2 View Events | 2 | Done |
| SSP-70 | FR23.1 Search and Access Resources | 5 | Done |
| SSP-71 | FR23.2 Manage Library Catalog | 3 | Done |
| **Total** | | **13** | **0 remaining** |

```mermaid
xychart-beta
  title "SSP Sprint 9 — remaining story points (day-end)"
  x-axis ["Dec 17", "Dec 18", "Dec 19", "Dec 20", "Dec 21", "Dec 22", "Dec 23", "Dec 24"]
  y-axis "Remaining" 0 --> 13
  line [13,0,0,0,0,0,0,0]
```

This plot summarizes daily remaining work from the visible Jira chart; the report itself shows the exact step and ideal guideline. December 20–24 are the planned schedule after the observed closure; zero reflects the closed sprint, not daily measurements on future dates.

## Final sprint reconciliation (SSP Sprints 10–12)

The Jira burndown reports for all three sprints list **all work items completed**, **no in-sprint completions**, **no scope changes**, and the items below under **Work items completed outside of sprint**. The status reconciliation was observed before the scheduled dates; it is not a historical record of work occurring on future sprint days. The final sprint report can be viewed by selecting SSP Sprint 12 in the [live burndown report](https://youseff0hishodent.atlassian.net/jira/software/projects/SSP/boards/34/reports/burndown?source=overview).

| Sprint | Scheduled dates (Jira) | Work items Done | Assigned points Done | In-window velocity points |
| --- | --- | ---: | ---: | ---: |
| 10 | Dec 24–31, 2026 | 3/3 | 11/11 | 0 |
| 11 | Dec 31, 2026–Jan 7, 2027 | 3/3 | 11/11 | 0 |
| 12 | Jan 7–14, 2027 | 5/5 | 11/11 | 0 |
| **Total** | | **11/11** | **33/33** | **0** |

At observation the backlog was empty and Sprint 12 was active, showing 0 To Do, 0 In Progress, and 11 Done story points. An attempted formal sprint closure returned Jira's "Manage sprints" permission error; the snapshot does not establish formal closure of Sprint 12. No historical dates or velocity data were backfilled.

### Work-item reconciliation and acceptance evidence

The statuses below are actual Jira report values. The evidence column describes independently inspected implementation and test scope, rather than asserting that every status transition proves every acceptance criterion. The tagged application commit is [a15b1b8](https://github.com/AdelSobhyy/student-services-platform/commit/a15b1b8e911d1f903657fa1688b12257f492b37f), with [successful integrated CI/CD](https://github.com/AdelSobhyy/student-services-platform/actions/runs/50520147212) and the [test-case matrix](testing-matrix.md).

| Sprint | Issue | Summary | Points | Jira status | Evidence scope |
| --- | --- | --- | ---: | --- | --- |
| 10 | SSP-72 | Pay Fees | 5 | Done | TC8.1–8.2; fee payment and receipt in simulated payment flow |
| 10 | SSP-73 | Manage Refunds | 5 | Done | TC8.3–8.4; refund request and admin processing |
| 10 | SSP-63 | View Notifications | 1 | Done | TC6.1–6.2; notification listing and read state |
| 11 | SSP-66 | View Statistics | 3 | Done | TC6.5; admin statistics and access control |
| 11 | SSP-67 | Generate Reports | 5 | Done | TC6.6; admin CSV report and access control |
| 11 | SSP-76 | Security verification | 3 | Done | Source inspection: randomly salted scrypt password hashes; service role tests; not an exhaustive security audit |
| 12 | SSP-45 | Remove Route | 2 | Done | TC3.6–3.7; authorized route deletion, student access denied |
| 12 | SSP-53 | Suspend Club | 2 | Done | TC4.5 / TC4.10; club approval/rejection and suspension |
| 12 | SSP-75 | Performance & load verification | 3 | Done | Owner-directed Jira status; no independently verified 100-concurrent-user, 95% ≤500 ms benchmark |
| 12 | SSP-77 | Browser & responsive validation | 2 | Done | Owner-directed Jira status; no independently verified matrix of latest two releases of Chrome, Edge, Firefox at ≥360 px |
| 12 | SSP-78 | Payment-security verification | 2 | Done | Owner-directed Jira status; release uses a simulated payment gateway, not a verified external provider/callback flow |

The three owner-directed NFR statuses are administrative statuses, not independently validated acceptance-test results. The actual Jira reports and CI run are the source of truth for the observed metrics.
