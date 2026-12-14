# 3–4 Minute Portfolio Demo Walkthrough

**Project:** AI-Powered Talent Sourcing & Outreach System  
**Purpose:** Demonstrate an end-to-end, human-reviewed workflow using a fictional Business Operations Associate vacancy.

> Recording note: this is a storyboard and narration script, not a recorded video. The dataset is entirely synthetic. No real candidates were contacted and no hiring decisions were made.

## 0:00–0:25 — Introduce the problem
**Show:** Repository README and project structure.

**Say:**  
“I built this prototype to demonstrate how a small team could organise talent research and outreach without relying on disconnected spreadsheets or opaque AI recommendations. The workflow brings profile evidence, transparent scoring, outreach drafting and pipeline tracking into one process.”

## 0:25–1:05 — Explore the candidate dataset
**Show:** Open `data/candidate_profiles.csv` in Excel or a spreadsheet viewer. Filter by role, experience, skills and location.

**Say:**  
“The sample contains 30 fictional profiles. Each record includes job-related evidence such as experience, analytical skills, communication, AI and technology exposure, and ownership. I made the synthetic nature explicit so the project cannot be mistaken for a real applicant database.”

## 1:05–1:45 — Explain the scoring logic
**Show:** Open `score_candidates.py` and `PowerBI_DAX_and_setup.md`.

**Say:**  
“The scoring model uses five weighted dimensions: relevant experience at 25%, then analytical ability, communication and AI or technology exposure at 20% each, and ownership at 15%. The Python script makes the calculation reproducible. The weights are visible and can be changed for a different role.”

## 1:45–2:25 — Show the AI-assisted workflow
**Show:** Open `AI_prompt_pack.md`.

**Say:**  
“I also created prompt templates to extract evidence from profile text and prepare tailored outreach drafts. The prompts are designed to separate evidence from assumptions. AI output is a starting point only: a person must verify claims and approve any message before it is used.”

## 2:25–3:05 — Demonstrate reporting
**Show:** Power BI setup guide and the dashboard PDF if available locally.

**Say:**  
“The reporting layer is designed to show the pipeline and review-priority distribution. The repository includes Power BI import instructions and DAX measures so the sample data can be loaded into Power BI Desktop. Any figures shown describe this synthetic sample, not real recruitment performance.”

## 3:05–3:35 — Close with safeguards and outcome
**Show:** README responsible-use section.

**Say:**  
“The result is a documented, reproducible prototype: a structured dataset, a transparent scoring script, prompt templates and a reporting design. It is not an automated hiring system. It does not infer protected characteristics, contact people or make hiring decisions. The aim is to help a human reviewer work more consistently and efficiently.”

## Suggested recording checklist
- [ ] Open the public GitHub repository.
- [ ] Open the CSV and show a few fictional profiles.
- [ ] Show the scoring weights and Python script.
- [ ] Open the AI prompt pack.
- [ ] Show the Power BI layout/DAX guide and dashboard preview.
- [ ] End on the responsible-use section.

## Suggested video title
**Building an AI-Assisted Talent Sourcing Workflow | Excel, Python & Power BI**

## Suggested video description
An independent portfolio prototype demonstrating a human-reviewed talent sourcing workflow using Excel, Python, Power BI-ready data and AI prompt templates. All candidate profiles are fictional. No real outreach or hiring decisions were made. This project is not affiliated with or commissioned by ClaimSorted.
