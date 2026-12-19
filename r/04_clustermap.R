# Cluster map (pheatmap: heatmap with hierarchical clustering).
#
# Research question 4: Into what groups do the regions fall when clustered on
# their standardized indicators, and what sets each group apart?
#
# Matrix: 17 regions x 13 indicators for SY 2016-2017 (the only complete year).
# Scaling: each indicator is converted to a z-score with scale() (mean 0,
#          standard deviation 1), the same z-scores as the Python version.
# Clustering: hierarchical, Euclidean distance, Ward's linkage ("ward.D2" in R
#          is Ward's method, the same as method="ward" in Python/SciPy), on both
#          rows (regions) and columns (indicators).

source("r/common.R")
suppressPackageStartupMessages({
  library(pheatmap)
  library(RColorBrewer)
})
d <- load_data()

cols <- d$labels$column
snapshot <- d$regions %>% filter(school_year == "2016-2017")
mat <- as.matrix(snapshot[, cols])
rownames(mat) <- snapshot$short_name
colnames(mat) <- d$labels$short_label
stopifnot(nrow(mat) == 17, !anyNA(mat))

# 1. Standardize each indicator (z-score)
z <- scale(mat)

# 2. Heatmap with Ward's clustering on Euclidean distance; colours centred on 0
breaks <- seq(-3, 3, length.out = 101)
palette <- colorRampPalette(rev(brewer.pal(11, "RdBu")))(100)

# pheatmap measures text on a font-less device first; its warnings about the en dash are harmless
png(file.path(FIG_DIR, "R_04_clustermap.png"), width = 12, height = 10.5, units = "in", res = 200, type = "cairo")
suppressWarnings(pheatmap(
  z,
  scale = "none",                      # already standardized above
  clustering_distance_rows = "euclidean",
  clustering_distance_cols = "euclidean",
  clustering_method = "ward.D2",
  color = palette, breaks = breaks,
  border_color = "white", fontsize = 12, angle_col = 45,
  main = "Cluster Map of 17 Regions on 13 Standardized Education Indicators, SY 2016\u20132017\n(z-scores; red = above the regional average, blue = below; Ward's linkage, Euclidean distance)"
))
invisible(dev.off())
message("saved ", file.path(FIG_DIR, "R_04_clustermap.png"))

# 3. Save cluster membership (cut the region tree into 3 groups) to check it matches Python
hc <- hclust(dist(z, method = "euclidean"), method = "ward.D2")
membership <- data.frame(region = rownames(z), cluster = cutree(hc, k = 3))
write.csv(membership[order(membership$cluster, membership$region), ],
          file.path("outputs", "R_04_cluster_membership.csv"), row.names = FALSE)
message("saved outputs/R_04_cluster_membership.csv")
