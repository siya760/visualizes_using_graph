try:
    import numpy as np  # type: ignore
except Exception as e:  # pragma: no cover - runtime import error
    raise ImportError(
        "The 'numpy' package is required to run this script.\n"
        "Install it with: pip install numpy"
    ) from e

try:
    import matplotlib.pyplot as plt  # type: ignore
except Exception as e:  # pragma: no cover - runtime import error
    raise ImportError(
        "The 'matplotlib' package is required to run this script.\n"
        "Install it with: pip install matplotlib"
    ) from e

# Subjects
SUBJECTS = ["Math", "Science", "English", "History"]

# Synthetic dataset
np.random.seed(42)
N = 100
study_hours = np.random.choice([0, 2, 4, 6], N)
scores = {subj: np.clip(40 + study_hours*8 + np.random.normal(0, 7, N), 0, 100)
          for subj in SUBJECTS}

# ── 1. Bar chart: average score per subject ──
means = [scores[s].mean() for s in SUBJECTS]
plt.figure(figsize=(6,4))
plt.bar(SUBJECTS, means, color=["#58A6FF", "#3FB950", "#F78166", "#D2A8FF"])
plt.title("Average Score per Subject")
plt.ylabel("Score (0–100)")
plt.ylim(0, 100)
for i, val in enumerate(means):
    plt.text(i, val+1, f"{val:.1f}", ha="center")
plt.show()

# ── 2. Histogram: overall score distribution ──
all_scores = np.column_stack([scores[s] for s in SUBJECTS]).flatten()
plt.figure(figsize=(6,4))
plt.hist(all_scores, bins=20, color="#58A6FF", alpha=0.8)
plt.title("Overall Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")
plt.axvline(all_scores.mean(), color="red", linestyle="--", label=f"Mean={all_scores.mean():.1f}")
plt.legend()
plt.show()

# ── 3. Boxplot: Math scores by study group ──
groups = ["None", "Light", "Moderate", "Intensive"]
grp_data = [scores["Math"][study_hours == h] for h in [0,2,4,6]]
plt.figure(figsize=(6,4))
plt.boxplot(grp_data, labels=groups, patch_artist=True)
plt.title("Math Scores by Study Group")
plt.ylabel("Score")
plt.ylim(0, 105)
plt.show()
