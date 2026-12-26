# Reduce the raw Kaggle file to the nine columns used in the analysis.
# Input:  songs.csv  (download from Kaggle, see README)
# Output: songs_slim.csv
df <- read.csv("songs.csv")
cols <- c("popularity", "genre", "year", "duration_ms", "key", "mode",
          "tempo", "energy", "valence")
df_slim <- df[, cols]
write.csv(df_slim, "songs_slim.csv", row.names = FALSE)
