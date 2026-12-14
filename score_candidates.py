"""Transparent scoring demo for fictional candidate profiles. Requires pandas."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT = BASE / "candidate_profiles.csv"
OUTPUT = BASE / "scored_candidates_recomputed.csv"

LEVELS = {"Developing": 40, "Moderate": 70, "Strong": 100}
AI_LEVELS = {"Low": 40, "Medium": 70, "High": 100}

def score(row):
    experience = min(float(row["Experience_Years"]) / 4, 1) * 100
    return round(
        experience * 0.25
        + LEVELS[row["Analytical_Evidence"]] * 0.20
        + LEVELS[row["Communication_Evidence"]] * 0.20
        + AI_LEVELS[row["AI_Tool_Exposure"]] * 0.20
        + LEVELS[row["Ownership_Evidence"]] * 0.15, 1)

def review_band(value):
    if value >= 80:
        return "Priority for human review"
    if value >= 65:
        return "Consider for human review"
    return "Further evidence needed"

def main():
    data = pd.read_csv(INPUT)
    data["Weighted_Fit_Score_Recomputed"] = data.apply(score, axis=1)
    data["Review_Band_Recomputed"] = data["Weighted_Fit_Score_Recomputed"].apply(review_band)
    data.sort_values("Weighted_Fit_Score_Recomputed", ascending=False).to_csv(OUTPUT, index=False)
    print(f"Scored {len(data)} fictional profiles -> {OUTPUT.name}")
    print("Scores are review aids, not automated employment decisions.")

if __name__ == "__main__":
    main()
