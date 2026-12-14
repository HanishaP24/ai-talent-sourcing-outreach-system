# Power BI setup — Talent Sourcing Prototype

## Import
Import `candidate_profiles.csv` into Power BI Desktop and rename the table to `Candidates`.

## Suggested measures
```dax
Profiles Researched = COUNTROWS(Candidates)

Priority for Review =
CALCULATE(COUNTROWS(Candidates),
    Candidates[Review_Band] = "Priority for human review")

Qualified Profiles =
CALCULATE(COUNTROWS(Candidates),
    Candidates[Weighted_Fit_Score] >= 65)

Average Fit Score = AVERAGE(Candidates[Weighted_Fit_Score])

Profiles Contacted =
CALCULATE(COUNTROWS(Candidates),
    Candidates[Outreach_Status] <> "Not contacted")

Positive Responses =
CALCULATE(COUNTROWS(Candidates),
    Candidates[Outreach_Status] = "Positive response")

Outreach Response Rate =
DIVIDE([Positive Responses], [Profiles Contacted], 0)
```

## Suggested report layout
1. KPI cards: Profiles Researched, Qualified Profiles, Average Fit Score, Profiles Contacted.
2. Bar chart: profile count by Review_Band.
3. Bar chart: average score by Industry.
4. Detail table: Candidate_ID, target role, skills, score, review band and human review status.
5. Slicers: Industry, Location and AI_Tool_Exposure.

All profiles are fictional. The sample contains no real outreach or response activity; metrics must not be presented as actual recruiting performance.
