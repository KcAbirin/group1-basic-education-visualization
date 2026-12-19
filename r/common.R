# Shared settings for the R (ggplot2 / pheatmap) charts.
#
# Dataset: group1_education_wide.csv, built from DepEd data published by the
# Philippine Statistics Authority (PSA) in the 2019 and 2022 Philippine
# Statistical Yearbooks, Chapter 10. One row = one region in one school year.
#
# The Python scripts in ../python use the same CSV files and the same
# settings, so the R and Python outputs can be compared fairly.
# Run each script from the repository root, e.g.  Rscript r/01_scatterplot.R

suppressPackageStartupMessages({
  library(readr)
  library(dplyr)
  library(tidyr)
  library(ggplot2)
})

DATA_DIR <- file.path("data", "processed")
FIG_DIR <- file.path("outputs", "figures")
dir.create(FIG_DIR, showWarnings = FALSE, recursive = TRUE)

SOURCE_NOTE <- "Source: DepEd data published by PSA, 2019 and 2022 Philippine Statistical Yearbooks (Ch. 10)."

# Official region order used by PSA tables (NCR, CAR, then Regions I to XIII, then BARMM)
REGION_ORDER <- c(
  "NCR", "CAR", "I - Ilocos Region", "II - Cagayan Valley", "III - Central Luzon",
  "IV-A CALABARZON", "MIMAROPA", "V - Bicol Region", "VI - Western Visayas",
  "VII - Central Visayas", "VIII - Eastern Visayas", "IX - Zamboanga Peninsula",
  "X - Northern Mindanao", "XI - Davao Region", "XII - SOCCSKSARGEN",
  "XIII - Caraga", "ARMM/BARMM"
)
ISLAND_ORDER <- c("Luzon", "Visayas", "Mindanao")
YEAR_COLORS <- c("2015-2016" = "#0F9D8F", "2016-2017" = "#E9A23B")

# Load the data: regional rows (with short names and island groups) and national rows
load_data <- function() {
  wide <- read_csv(file.path(DATA_DIR, "group1_education_wide.csv"), show_col_types = FALSE)
  lookup <- read_csv(file.path(DATA_DIR, "region_lookup.csv"), show_col_types = FALSE)
  labels <- read_csv(file.path(DATA_DIR, "indicator_labels.csv"), show_col_types = FALSE)

  national <- filter(wide, is_national)
  regions <- wide %>% filter(!is_national) %>% left_join(lookup, by = "region")

  # Every region must have a lookup row; stop early if a name does not match
  if (any(is.na(regions$short_name))) {
    stop("Regions missing from region_lookup.csv: ",
         paste(unique(regions$region[is.na(regions$short_name)]), collapse = ", "))
  }
  list(regions = regions, national = national, lookup = lookup, labels = labels)
}

# '2015-2016' -> '2015–16' for compact axis labels
short_year <- function(sy) paste0(substr(sy, 1, 4), "\u2013", substr(sy, 8, 9))

# White background and readable font sizes (the same images go into the paper)
theme_g1 <- function() {
  theme_minimal(base_size = 13) +
    theme(
      plot.background = element_rect(fill = "white", colour = NA),
      plot.title = element_text(face = "bold", size = 15),
      plot.caption = element_text(colour = "#555555", size = 9, hjust = 0),
      plot.caption.position = "plot",
      panel.border = element_rect(colour = "#cccccc", fill = NA),
      strip.text = element_text(face = "bold", size = 14)
    )
}

# Nudge label positions apart so end-of-line labels do not overlap.
# Same rule as spread_labels() in python/common.py.
spread_labels <- function(values, min_gap, low, high) {
  ord <- order(values)
  placed <- numeric(length(values))
  previous <- low - min_gap
  for (i in ord) {
    y <- max(values[i], previous + min_gap)
    placed[i] <- y
    previous <- y
  }
  overflow <- max(placed) - high
  if (overflow > 0) placed <- placed - overflow
  placed
}

save_plot <- function(plot, name, width, height) {
  path <- file.path(FIG_DIR, name)
  ggsave(path, plot, width = width, height = height, dpi = 200, bg = "white")
  message("saved ", path)
}
