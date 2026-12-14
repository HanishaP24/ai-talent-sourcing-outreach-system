# AI-Powered Talent Sourcing & Outreach System

**Independent portfolio prototype by Hanisha Pagarani**  
**Tools:** Excel, Python, Power BI (import-ready data and DAX guide), AI prompt templates.

A human-reviewed workflow demonstration for a hypothetical Business Operations Associate role. It illustrates how a small team could structure talent research, organise profile evidence, calculate transparent review-priority scores, prepare outreach drafts and monitor pipeline activity.

## Project files
- [30-profile synthetic candidate dataset](data/candidate_profiles.csv) — fictional profiles and job-related evidence fields.
- [Python scoring script](score_candidates.py) — reproducible weighted scoring example.
- [Power BI setup and DAX guide](PowerBI_DAX_and_setup.md) — import instructions, measures and report layout.
- [AI prompt pack](AI_prompt_pack.md) — prompts for evidence extraction, outreach drafting and human review.
- [Static dashboard preview](dashboard/index.html) — browser-based illustration of the synthetic sample.
- [Demo walkthrough](DEMO_WALKTHROUGH.md) — suggested screen-recording sequence and narration.

## Scoring framework
| Dimension | Weight |
|---|---:|
| Relevant experience | 25% |
| Analytical ability | 20% |
| Communication | 20% |
| AI and technology exposure | 20% |
| Ownership and initiative | 15% |

Scores are review aids only, not automated hiring decisions or rejection criteria.

## Run the Python example
1. Install Python 3 and pandas: `pip install pandas`
2. Place `candidate_profiles.csv` in the same folder as `score_candidates.py` (the repository copy is in `data/`).
3. Run `python score_candidates.py`.
4. The script writes `scored_candidates_recomputed.csv`.

## Power BI
Import `data/candidate_profiles.csv` into Power BI Desktop, rename the table to `Candidates`, and follow `PowerBI_DAX_and_setup.md`.

## Responsible-use boundaries
- All 30 profiles and names are fictional; they do not represent real people or applicants.
- No real outreach, interviews, hiring decisions or recruitment outcomes are represented.
- AI is an assistive drafting and evidence-organisation concept only. A human must verify every claim and approve any communication.
- Do not infer or score protected or sensitive characteristics. Any real-world use requires lawful, relevant, consistently applied criteria and appropriate privacy, notice and retention controls.
- Dashboard metrics describe this synthetic sample, not operational performance.

This is an independent portfolio project and is not affiliated with or commissioned by ClaimSorted.
