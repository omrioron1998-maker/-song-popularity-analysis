"""Mode, key, and song length vs. popularity in 550,622 songs.

Input: songs_slim.csv (see prepare_data.R and README for the data source).
Prints every table reported in the README.
"""
import numpy as np
import pandas as pd
from scipy import stats

df = pd.read_csv("songs_slim.csv")

KEY_MAP = {
    0: "C", 1: "C#", 2: "D", 3: "D#", 4: "E", 5: "F",
    6: "F#", 7: "G", 8: "G#", 9: "A", 10: "A#", 11: "B",
}
df["key_name"] = df["key"].map(KEY_MAP)
df["mode_name"] = df["mode"].map({1: "Major", 0: "Minor"})
df["scale"] = df["key_name"] + " " + df["mode_name"]
df["duration_min"] = df["duration_ms"] / 60000.0
df["is_hit50"] = (df["popularity"] >= 50).astype(int)
df["is_hit70"] = (df["popularity"] >= 70).astype(int)
df["is_black_key"] = df["key_name"].isin(["C#", "D#", "F#", "G#", "A#"])
df["decade"] = (df["year"] // 10) * 10

bins = [0, 2.5, 3.5, 4.5, 6.0, 200]
labels = ["< 2:30", "2:30-3:30", "3:30-4:30", "4:30-6:00", "6:00+"]
df["length_bucket"] = pd.cut(df["duration_min"], bins=bins, labels=labels)

# 1. Major vs Minor
m_all = df.groupby("mode_name").agg(
    count=("popularity", "count"),
    mean=("popularity", "mean"),
    median=("popularity", "median"),
    zero_pct=("popularity", lambda x: (x == 0).mean() * 100),
    hit50_pct=("is_hit50", lambda x: x.mean() * 100),
    hit70_pct=("is_hit70", lambda x: x.mean() * 100),
)
maj = df[df["mode"] == 1]["popularity"]
min_ = df[df["mode"] == 0]["popularity"]
u_stat, p_val = stats.mannwhitneyu(maj, min_)
cohen_d = (min_.mean() - maj.mean()) / np.sqrt((maj.var() + min_.var()) / 2)
print("== Major vs Minor ==")
print(m_all.round(2))
print(f"Mann-Whitney U = {u_stat:.0f}, p = {p_val:.3g}, Cohen's d = {cohen_d:.3f}")

# Sensitivity: active tracks only (popularity > 0)
active = df[df["popularity"] > 0].groupby("mode_name")["popularity"].mean()
print("\nMean popularity, active tracks only:")
print(active.round(2))

# Minor advantage within each genre
by_genre = df.groupby(["genre", "mode_name"])["popularity"].mean().unstack()
by_genre["Diff_Min_Maj"] = by_genre["Minor"] - by_genre["Major"]
print("\n== Minor - Major by genre ==")
print(by_genre.round(2).sort_values("Diff_Min_Maj", ascending=False))

# 2. Keys & 24 scales (volume vs. rate)
scale_stats = df.groupby("scale").agg(
    total_songs=("popularity", "count"),
    mean_pop=("popularity", "mean"),
    median_pop=("popularity", "median"),
    hits_70_count=("popularity", lambda x: (x >= 70).sum()),
    hits_70_rate=("popularity", lambda x: (x >= 70).mean() * 100),
).sort_values("mean_pop", ascending=False)
print("\n== Top 5 scales ==")
print(scale_stats.head(5).round(2))
print("\n== Bottom 5 scales ==")
print(scale_stats.tail(5).round(2))

# 3. Confounder check: black keys within genres
bw_genre = df.groupby(["genre", "is_black_key"])["popularity"].mean().unstack()
bw_genre["Diff_Black_White"] = bw_genre[True] - bw_genre[False]
black_share = df.groupby("genre")["is_black_key"].mean() * 100
bw_genre["black_key_share_pct"] = black_share
print("\n== Black-key advantage within genre ==")
print(bw_genre.round(2))

# 4. Duration buckets (streaming era) & mode x duration
d_recent = df[df["year"] >= 2018].groupby("length_bucket", observed=False).agg(
    count=("popularity", "count"),
    mean=("popularity", "mean"),
    hit50_pct=("is_hit50", lambda x: x.mean() * 100),
)
print("\n== Duration, 2018-2025 ==")
print(d_recent.round(2))

piv_hit = df.pivot_table(
    index="mode_name", columns="length_bucket", values="is_hit50",
    aggfunc=lambda x: x.mean() * 100, observed=False,
)
print("\n== Hit rate (%) by mode x duration ==")
print(piv_hit.round(2))

# 5. Trends by decade
dec = df[df["decade"] >= 1960].groupby(["decade", "mode"])["popularity"].mean().unstack()
dec.columns = ["Minor_mean", "Major_mean"]
dec["Diff_Min_Maj"] = dec["Minor_mean"] - dec["Major_mean"]
print("\n== Minor - Major by decade ==")
print(dec.round(2))
