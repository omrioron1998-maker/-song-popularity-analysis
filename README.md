# What Makes a Hit? Mode, Key, and Song Length in 550,622 Songs

Do minor-key songs outperform major-key songs? Are "black key" scales (G#, F#, C#) really more successful, or is that a genre confound? And how short does a song need to be in the streaming era?

This project analyzes **550,622 songs (1900–2025)** from the Kaggle dataset
[550K Spotify Songs: Audio, Lyrics & Genres](https://www.kaggle.com/datasets/serkantysz/550k-spotify-songs-audio-lyrics-and-genres),
reduced to nine columns: `popularity, genre, year, duration_ms, key, mode, tempo, energy, valence`.

## Findings

### 1. Minor vs. Major across genres

| Mode | Songs | Mean popularity | Median | Hit rate (popularity ≥ 50) |
|---|---:|---:|---:|---:|
| Minor | 183,159 | 18.08 | 15 | 5.95% |
| Major | 367,463 | 17.32 | 14 | 5.34% |

**Minor wins, barely.** With half a million songs the gap is wildly significant
(p < 10⁻³⁶), but the effect size is tiny (Cohen's d = 0.04, under one popularity point).
Minor leads in 8 of 10 genres — most clearly Pop (+2.53 points) and R&B (+1.90);
Major leads only in Country (−0.70) and Rock (−0.49).

![Minor vs Major popularity by genre](figures/mode_by_genre.png)
*Figure 1. Difference in mean Spotify popularity (Minor − Major) across all 10 top-level genres.*

---

### 2. Popularity across all 24 scales

The top scales are dominated by minor and black-key tonalities — led by G# Minor (19.16),
F# Minor (18.98), and C# Minor (18.98) — while open-guitar-key territory (C, A, E, D, and
G Major) sits at the bottom. Even so, the total spread from top to bottom is only 2.39
popularity points around the overall mean (17.58).

![Mean Spotify popularity by musical scale](figures/popularity_by_scale.png)
*Figure 2. Mean Spotify popularity across all 24 musical scales relative to the dataset mean (17.58).*

---

### 3. The "black keys" effect is mostly a genre confound

Keyboard- and production-heavy genres (Hip-Hop 45.5% black-key, R&B 38.7%) are more popular
overall than guitar-driven genres (Rock/Folk 26–30%). Within Hip-Hop or Rock, the
black-key advantage nearly vanishes; in Pop it survives (+2.29 points).

![Black-key share and popularity by genre](figures/black_keys_confound.png)
*Figure 3. Share of songs in black-key scales (%) versus mean popularity by genre. Bubble size reflects track count.*

---

### 4. Song length in the streaming era

In the streaming era (2018–2025), 2:30–3:30 is the sweet spot — reaching an 8.72% hit rate,
roughly 3.4× higher than songs over 6 minutes (2.60%). The winning combination overall is
minor mode at 2:30–3:30 (mean 19.52, 7.13% hits).

![Hit rate by duration bucket in the streaming era](figures/duration_hit_rate.png)
*Figure 4. Hit rate (popularity ≥ 50) by track duration bucket for songs released between 2018 and 2025.*

## Robustness

27% of tracks (148,778) have popularity 0 — old recordings, deluxe editions, unplayed
catalog. Excluding them (popularity > 0 only) leaves the trend unchanged
(minor 24.69 vs. major 23.78).

## Caveats

- **Popularity is a snapshot, not a lifetime measure.** Spotify popularity reflects recent
  listening, so older songs compete with current catalog on unequal terms.
- **No track IDs in the slim file**, so duplicate versions of the same recording
  (visible even in a 20-row sample) cannot be deduplicated.
- **Genre is a single label** per track and likely artist-level, which blurs genre-stratified checks.
- Key/mode come from automated audio analysis and carry classification error,
  especially for older or live recordings.

### Measurement Reliability Check (Qualitative Audit)

Because automated audio analysis can misclassify distorted guitars, power chords, and modal riffs, I audited duplicate recordings and genre-mislabeled tracks in the full raw dataset:

- **Duplicate-version inconsistency:** Across 6 major metal bands (`Black Sabbath`, `Megadeth`, `Pantera`, `Opeth`, `Gojira`, `Death`), 279 songs appear in multiple versions (remasters,
