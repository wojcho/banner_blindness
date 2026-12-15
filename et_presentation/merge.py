#!/usr/bin/env python3
"""
Merge duplicated AOI (.Rectangle) columns from Tobii/eye-tracking export
and plot key fixation metrics.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# ---------------------------------------------------------------------------
# 1. Load data
# ---------------------------------------------------------------------------
INPUT = Path("./total.tsv")
df = pd.read_csv(INPUT, sep="\t")

print(f"Loaded {df.shape[0]} rows × {df.shape[1]} columns")

# ---------------------------------------------------------------------------
# 2. Coalesce duplicated .Rectangle columns
# ---------------------------------------------------------------------------
# Groups that need merging (base name → list of actual column names)
METRIC_BASES = [
    "Total_duration_of_whole_fixations.Rectangle",
    "Average_duration_of_whole_fixations.Rectangle",
    "Number_of_whole_fixations.Rectangle",
    "Time_to_first_whole_fixation.Rectangle",
    "Duration_of_first_whole_fixation.Rectangle",
]

def coalesce_group(df: pd.DataFrame, base: str) -> pd.Series:
    """Return a Series that takes the first non-null value across all
    columns that start with `base` (including the bare name and .1, .2 …)."""
    cols = [c for c in df.columns if c == base or c.startswith(base + ".")]
    if not cols:
        raise ValueError(f"No columns found for base '{base}'")
    # Convert to numeric (empty strings / blanks become NaN)
    sub = df[cols].apply(pd.to_numeric, errors="coerce")
    # first non-null along axis=1
    return sub.bfill(axis=1).iloc[:, 0]


cleaned = df[["Recording", "Participant", "Timeline", "TOI", "Interval", "Media",
              "Duration_of_interval"]].copy()

for base in METRIC_BASES:
    short_name = base.replace(".Rectangle", "")  # e.g. Total_duration_of_whole_fixations
    cleaned[short_name + "_AOI"] = coalesce_group(df, base)

# Also keep the already-aggregated (non-AOI) overall metrics that the export provided
for col in ["Total_duration_of_whole_fixations",
            "Average_duration_of_whole_fixations",
            "Number_of_whole_fixations",
            "Duration_of_first_whole_fixation"]:
    if col in df.columns:
        cleaned[col] = pd.to_numeric(df[col], errors="coerce")

# Convenience: extract a clean stimulus category from the Media column
cleaned["Stimulus"] = cleaned["Media"].str.replace(r" Recording\d+$", "", regex=True)
cleaned["RecNum"] = cleaned["Media"].str.extract(r"Recording(\d+)$").astype(int)

# Ensure interval duration is numeric and positive
cleaned["Duration_of_interval"] = pd.to_numeric(
    cleaned["Duration_of_interval"], errors="coerce"
)
valid_duration = cleaned["Duration_of_interval"].where(
    cleaned["Duration_of_interval"] > 0
)

# Normalize each row by duration of recording, to a new column
for col in [
    "Total_duration_of_whole_fixations",
    "Total_duration_of_whole_fixations_AOI",
]:
    cleaned[col + "_pct_interval"] = (
        100 * cleaned[col] / valid_duration
    )

for col in [
    "Number_of_whole_fixations",
    "Number_of_whole_fixations_AOI",
]:
    cleaned[col + "_per_second"] = (
        1000 * cleaned[col] / valid_duration
    )


print("\nCleaned columns:")
print(cleaned.columns.tolist())
print("\nSample of coalesced AOI metrics:")
print(cleaned[["Media",
               "Total_duration_of_whole_fixations_AOI",
               "Average_duration_of_whole_fixations_AOI",
               "Number_of_whole_fixations_AOI",
               "Time_to_first_whole_fixation_AOI",
               "Duration_of_first_whole_fixation_AOI"]].head(10).to_string())

# ---------------------------------------------------------------------------
# 3. Save cleaned table
# ---------------------------------------------------------------------------
# out_csv = Path("eye_tracking_cleaned.csv")
# cleaned.to_csv(out_csv, index=False)
# print(f"\nCleaned data written to {out_csv}")

# ---------------------------------------------------------------------------
# 4. Plots
# ---------------------------------------------------------------------------
# Metrics we want to visualise (prefer the overall/aggregated ones when available,
# otherwise fall back to the coalesced AOI columns)
plot_metrics = {
    "Duration of interval (ms)": "Duration_of_interval",

    "Time to first fixation AOI (ms)": "Time_to_first_whole_fixation_AOI",

    "Total duration of fixations (ms)": "Total_duration_of_whole_fixations",
    "Total duration of fixations AOI (ms)": "Total_duration_of_whole_fixations_AOI",

    # "Average duration of fixations (ms)": "Average_duration_of_whole_fixations",
    # "Average duration of fixations AOI (ms)": "Average_duration_of_whole_fixations_AOI",

    "Number of fixations": "Number_of_whole_fixations",
    "Number of fixations AOI": "Number_of_whole_fixations_AOI",

    # "Duration of first fixation (ms)": "Duration_of_first_whole_fixation",
    # "Duration of first fixation AOI (ms)": "Duration_of_first_whole_fixation_AOI",
}

# Order stimuli for consistent x-axis
stimulus_order = [
    "captchapigeon",
    "ecommercepigeontechnology",
    "ecommercepigeonclothes",
    "encyclopediapigeonbiology",
    "encyclopediapigeonhistory",
    "gallerypigeonnature",
    "gallerypigeonlandmarks",
    "newspaperpigeonpolitics",
    "newspaperpigeonfinance",
]

# ---------- Figure 1: bar plots per metric, grouped by stimulus ----------
fig, axes = plt.subplots(3, 2, figsize=(16, 8))
axes = axes.ravel()

for ax, (title, col) in zip(axes, plot_metrics.items()):
    # Aggregate mean ± std across the 5 recordings for each stimulus
    grp = cleaned.groupby("Stimulus")[col].agg(["mean", "std", "count"]).reindex(stimulus_order)
    x = np.arange(len(grp))
    bars = ax.bar(x, grp["mean"], yerr=grp["std"], capsize=4, color="steelblue", alpha=0.85)
    ax.set_xticks(x)
    ax.set_xticklabels([s.replace("pigeon", "\n") for s in grp.index],
                       rotation=0, fontsize=8, ha="center")
    ax.set_title(title, fontsize=11)
    ax.set_ylabel("Value")
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    # Annotate means
    for bar, mean in zip(bars, grp["mean"]):
        if pd.notna(mean):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                    f"{mean:.0f}", ha="center", va="bottom", fontsize=7)

fig.suptitle("Eye-tracking metrics by stimulus (mean ± SD across 5 recordings)",
             fontsize=14, y=1.01)
plt.tight_layout()
fig.savefig("metrics_by_stimulus.png", dpi=150, bbox_inches="tight")
print("Saved metrics_by_stimulus.png")

# ---------- Figure 2: line plot of each metric across the 9 stimuli for every recording ----------
fig2, axes2 = plt.subplots(3, 2, figsize=(16, 8), sharex=True)
axes2 = axes2.ravel()

for ax, (title, col) in zip(axes2, plot_metrics.items()):
    for rec in sorted(cleaned["RecNum"].unique()):
        sub = cleaned[cleaned["RecNum"] == rec].set_index("Stimulus").reindex(stimulus_order)
        ax.plot(range(len(stimulus_order)), sub[col], marker="o", label=f"Rec {rec}", linewidth=1.5)
    ax.set_title(title, fontsize=11)
    ax.set_ylabel("Value")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend(fontsize=7, loc="best")

axes2[-1].set_xticks(range(len(stimulus_order)))
axes2[-1].set_xticklabels([s.replace("pigeon", "\n") for s in stimulus_order],
                          fontsize=8)
fig2.suptitle("Eye-tracking metrics across stimuli (one line per recording)",
              fontsize=14, y=1.01)
plt.tight_layout()
fig2.savefig("metrics_per_recording.png", dpi=150, bbox_inches="tight")
print("Saved metrics_per_recording.png")

# ---------- Figure 3: scatter – total fixation duration vs number of fixations ----------
fig3, ax3 = plt.subplots(figsize=(8, 6))
for stim in stimulus_order:
    mask = cleaned["Stimulus"] == stim
    ax3.scatter(cleaned.loc[mask, "Number_of_whole_fixations"],
                cleaned.loc[mask, "Total_duration_of_whole_fixations"],
                label=stim, s=60, alpha=0.8)
ax3.set_xlabel("Number of whole fixations")
ax3.set_ylabel("Total duration of whole fixations (ms)")
ax3.set_title("Total fixation duration vs. number of fixations")
ax3.legend(fontsize=7, bbox_to_anchor=(1.02, 1), loc="upper left")
ax3.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
fig3.savefig("total_vs_number.png", dpi=150, bbox_inches="tight")
print("Saved total_vs_number.png")

# -------------


# Save a plot of Time_to_first_whole_fixation_AOI
col = "Time_to_first_whole_fixation_AOI"

grp = cleaned.groupby("Stimulus")[col].agg(["mean", "std"]).reindex(stimulus_order)

fig, ax = plt.subplots(figsize=(12, 5))
x = np.arange(len(stimulus_order))

ax.bar(x, grp["mean"], yerr=grp["std"], capsize=4,
       color="steelblue", alpha=0.85)
ax.set_xticks(x)
ax.set_xticklabels([s.replace("pigeon", "\n") for s in stimulus_order])
ax.set_ylabel("Time to first fixation AOI (ms)")
ax.set_title("Time to first fixation AOI by stimulus (mean ± SD)")
ax.grid(axis="y", linestyle="--", alpha=0.4)

fig.tight_layout()
fig.savefig("time_to_first_fixation_AOI.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Saved time_to_first_fixation_AOI.png")



# ------------------

paired_metrics = [
    (
        "Fixation time (% of interval)",
        "Total_duration_of_whole_fixations_pct_interval",
        "Total_duration_of_whole_fixations_AOI_pct_interval",
    ),
    (
        "Fixations per second",
        "Number_of_whole_fixations_per_second",
        "Number_of_whole_fixations_AOI_per_second",
    ),
]

fig, axes = plt.subplots(1, 2, figsize=(16, 7))
axes = axes.ravel()
x = np.arange(len(stimulus_order))
width = 0.36

for ax, (title, usual_col, aoi_col) in zip(axes, paired_metrics):
    # Means and SDs for the two metrics
    usual = cleaned.groupby("Stimulus")[usual_col].agg(["mean", "std"]).reindex(stimulus_order)
    aoi = cleaned.groupby("Stimulus")[aoi_col].agg(["mean", "std"]).reindex(stimulus_order)

    ax.bar(x - width / 2, usual["mean"], width,
           yerr=usual["std"], capsize=3, label="Whole", alpha=0.85)
    ax.bar(x + width / 2, aoi["mean"], width,
           yerr=aoi["std"], capsize=3, label="AOI", alpha=0.85)

    ax.set_title(title)
    ax.set_ylabel("Mean ± SD (normalized)")
    ax.set_xticks(x)
    ax.set_xticklabels([s.replace("pigeon", "\n") for s in stimulus_order],
                       fontsize=8)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    # Per-recording AOI / whole ratio; skip rows where whole is zero or missing
    ratio = cleaned[aoi_col].div(
        cleaned[usual_col].where(cleaned[usual_col] != 0)
    )
    ratio_by_stimulus = (
        cleaned.assign(_ratio=ratio)
        .groupby("Stimulus")["_ratio"]
        .mean()
        .reindex(stimulus_order)
    )

    ratio_ax = ax.twinx()
    ratio_ax.plot(x, ratio_by_stimulus, color="black", marker="o",
                  linestyle="--", label="AOI / whole")
    ratio_ax.set_ylabel("AOI / whole ratio")

    # Combine legends from both y-axes
    handles1, labels1 = ax.get_legend_handles_labels()
    handles2, labels2 = ratio_ax.get_legend_handles_labels()
    ax.legend(handles1 + handles2, labels1 + labels2,
              fontsize=8, loc="best")

fig.suptitle("Fixation metrics by stimulus: whole, AOI, and AOI/whole ratio")
fig.tight_layout()
fig.savefig("paired_metrics_by_stimulus.png", dpi=150, bbox_inches="tight")
plt.close(fig)
print("Saved paired_metrics_by_stimulus.png")




print("\nDone.")
