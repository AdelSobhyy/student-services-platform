# PM4 sprint evidence
Observed directly from the SSP Jira board and its reports on December 19, 2026.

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
| SSP Sprint 10 | 11 | 11 | Closed |
| SSP Sprint 11 | 11 | 11 | Closed |
| SSP Sprint 12 | 11 | 11 | Closed |

Completed points = 146; average = 146 ÷ 12 = **12.17 story points per closed sprint**. Jira reports zero initial commitment in Sprints 1–5; points completed despite zero initial commitment or exceeding commitment are shown as reported, not corrected or inferred.

```mermaid
xychart-beta
  title "Completed story points per closed sprint"
  x-axis [S1, S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S12]
  y-axis "Story points" 0 --> 30
  bar [13,12,12,12,0,25,13,13,13,11,11,11]
```

## Final sprint burndown (SSP Sprint 12)

**Scheduled:** 7–14 January 2027. Jira records 11 story points committed, 11 completed and zero remaining across five Done work items, with no scope changes. All five items were already Done when the sprint window opened, so the recorded remaining-work line stays at zero across the planned dates.

| Work item | Summary | Story points | Status |
| --- | --- | ---: | --- |
| SSP-45 | Remove Route | 2 | Done |
| SSP-53 | Suspend Club | 2 | Done |
| SSP-75 | Performance & load verification | 3 | Done |
| SSP-77 | Browser & responsive validation | 2 | Done |
| SSP-78 | Payment-security verification | 2 | Done |
| **Total** | | **11** | **0 remaining** |

```mermaid
xychart-beta
  title "SSP Sprint 12 — remaining story points (day-end)"
  x-axis ["Jan 7", "Jan 8", "Jan 9", "Jan 10", "Jan 11", "Jan 12", "Jan 13", "Jan 14"]
  y-axis "Remaining" 0 --> 11
  line [0,0,0,0,0,0,0,0]
```

This plot summarizes the recorded remaining work from the visible Jira chart; the report itself shows the exact step and ideal guideline.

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
