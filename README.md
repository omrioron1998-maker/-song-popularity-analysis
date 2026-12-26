# What Makes a Hit? Mode, Key, and Song Length in 550,622 Songs

Do minor-key songs outperform major-key songs? Are "black key" scales (G#, F#, C#) really more successful, or is that a genre confound? And how short does a song need to be in the streaming era?

This project analyzes **550,622 songs (1900–2025)** from the Kaggle dataset
[550K Spotify Songs: Audio, Lyrics & Genres](https://www.kaggle.com/datasets/serkantysz/550k-spotify-songs-audio-lyrics-and-genres),
reduced to nine columns: `popularity, genre, year, duration_ms, key, mode, tempo, energy, valence`.

## Headline findings

| Mode | Songs | Mean popularity | Median | Hit rate (popularity ≥ 50) |
|---|---:|---:|---:|---:|
| Minor | 183,159 | 18.08 | 15 | 5.95% |
| Major | 367,463 | 17.32 | 14 | 5.34% |

- **Minor wins, barely.** With half a million songs the gap is wildly significant
  (p < 10⁻³⁶), but the effect size is tiny (Cohen's d = 0.04, under one popularity point).
  Minor leads in 8 of 10 genres — most clearly Pop (+2.53 points) and R&B (+1.90);
  Major leads only in Country and Rock.
- **The "black keys" effect is mostly a confound.** The top scales are G# Minor (19.16),
  F# Minor (18.98), and C# Minor (18.98); the bottom is open-guitar-key territory
  (G, D, E Major). But keyboard/production genres (Hip-Hop 45.5% black-key, R&B 38.7%)
  are more popular overall than guitar genres (Rock/Folk 26–30%). Within Hip-Hop or Rock,
  the black-key advantage nearly vanishes; in Pop it survives (+2.29 points).
- **Length:** in the streaming era (2018–2025), 2:30–3:30 is the sweet spot —
  a 3.4× higher hit rate than songs over 6 minutes. The winning combination overall is
  minor mode at 2:30–3:30 (mean 19.52, 7.13% hits).

## Visuals

### 1. Minor vs. Major across genres
![Minor vs Major popularity by genre](figures/mode_by_genre.png)

### 2. The "black keys" genre confound
![Black-key share and popularity by genre](figures/black_keys_confound.png)

### 3. Song length vs. hit rate (2018–2025)
![Hit rate by duration bucket in the streaming era](figures/duration_hit_rate.png)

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

- **Duplicate-version inconsistency:** Across 6 major metal bands (`Black Sabbath`, `Megadeth`, `Pantera`, `Opeth`, `Gojira`, `Death`), 279 songs appear in multiple versions (remasters, live, studio). In **90 of them (32.3%)**, Spotify assigns opposite `mode` values (Major vs. Minor) to different versions of the same song.
  - Example: Death's *"1,000 Eyes"* is tagged `F# Minor` (studio remaster) vs. `D Major` (live, despite a `valence` of `0.033`).
  - Example: Red Hot Chili Peppers' *"Can't Stop"* appears as `A Major` (popularity 87) and `E Minor` (popularity 57 and 36), while *"Californication"* appears 5 separate times (popularity ranging from 0 to 86).
- **Coarse genre labels:** Metal has no top-level label in `genre`. Out of **97,045 tracks** tagged with `metal` in the raw `niche_genres` column (17.6% of the dataset), **94.8% (91,971)** are folded into `Rock`, with the remaining 5.2% split mainly across `Hip-Hop` (2,586), `Electronic` (1,821), and `Folk` (499). Even within those metal tracks, Spotify still classifies **58.4%** as Major and **41.6%** as Minor, likely reflecting classifier bias on heavy/modal guitar riffs rather than musical intent.

## Reproduce

1. Download `songs.csv` from the Kaggle dataset above (not redistributed here).
2. `Rscript src/prepare_data.R` — reduces it to `songs_slim.csv` (9 columns).
3. `pip install -r requirements.txt && python src/analysis.py` — prints all tables above.
4. `python src/make_plots.py` — generates the charts in `figures/`.

## Repository contents

- `src/prepare_data.R` — column reduction (R)
- `src/analysis.py` — mode/key/duration analysis, Mann-Whitney U, Cohen's d,
  genre confounder check, decade trends (Python: pandas, numpy, scipy)
- `src/make_plots.py` — generates portfolio-ready visualizations (`matplotlib`)
- `figures/` — exported PNG charts
- `requirements.txt`
