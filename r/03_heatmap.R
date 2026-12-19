# Heatmaps (ggplot2 geom_tile).
#
# Research question 3: Which regions and years stand out as high or low, and
# which indicators are most strongly correlated?
#
# 03a: region x school year matrix of elementary cohort survival rates.
# 03b: Spearman correlation matrix of the 13 indicators for SY 2016-2017, the
#      only school year in which every indicator is available for all 17
#      regions. Spearman (rank) correlation is used because n = 17 and a few
#      regions (e.g. BARMM) are extreme; ranks are less affected by them.

source("r/common.R")
d <- load_data()
short <- setNames(d$lookup$short_name, d$lookup$region)

# ---------------- 03a: survival rate by region and school year ----------------
YEARS <- c("2015-2016", "2016-2017", "2017-2018", "2018-2019", "2019-2020", "2020-2021")
tiles <- d$regions %>%
  filter(school_year %in% YEARS) %>%
  transmute(
    region = factor(short[region], levels = rev(short[REGION_ORDER])),  # NCR at the top
    year = factor(short_year(school_year), levels = short_year(YEARS)),
    value = csr_elementary
  )

p1 <- ggplot(tiles, aes(year, region, fill = value)) +
  geom_tile(colour = "white", linewidth = 0.6) +
  geom_text(aes(label = sprintf("%.1f", value), colour = value > 80), size = 3.8, show.legend = FALSE) +
  scale_colour_manual(values = c(`TRUE` = "white", `FALSE` = "black")) +
  scale_fill_distiller(palette = "YlGnBu", direction = 1, name = "Elementary cohort\nsurvival rate (%)") +
  labs(
    title = "Elementary Cohort Survival Rate by Region and School Year",
    x = "School year", y = "Region",
    caption = paste("Darker = more students reach Grade 6.", SOURCE_NOTE)
  ) +
  theme_g1() +
  theme(panel.grid = element_blank())

save_plot(p1, "R_03a_heatmap_survival.png", width = 9.5, height = 9)

# ---------------- 03b: correlation among the 13 indicators ----------------
cols <- d$labels$column
snapshot <- d$regions %>% filter(school_year == "2016-2017") %>% select(all_of(cols))
stopifnot(nrow(snapshot) == 17, !anyNA(snapshot))

corr <- cor(snapshot, method = "spearman")
colnames(corr) <- rownames(corr) <- d$labels$short_label
corr_long <- as.data.frame(as.table(corr)) %>%
  rename(row = Var1, col = Var2, rho = Freq) %>%
  mutate(row = factor(row, levels = rev(d$labels$short_label)),
         col = factor(col, levels = d$labels$short_label))

p2 <- ggplot(corr_long, aes(col, row, fill = rho)) +
  geom_tile(colour = "white", linewidth = 0.6) +
  geom_text(aes(label = sprintf("%.2f", rho), colour = abs(rho) > 0.6), size = 3, show.legend = FALSE) +
  scale_colour_manual(values = c(`TRUE` = "white", `FALSE` = "black")) +
  scale_fill_distiller(palette = "BrBG", direction = 1, limits = c(-1, 1),
                       name = "Spearman\ncorrelation (\u03c1)") +
  labs(
    title = "Spearman Correlation Among the 13 Education Indicators, SY 2016\u20132017",
    x = NULL, y = NULL,
    caption = paste("n = 17 regions. Green = move together; brown = move in opposite directions.", SOURCE_NOTE)
  ) +
  theme_g1() +
  theme(panel.grid = element_blank(), axis.text.x = element_text(angle = 45, hjust = 1))

save_plot(p2, "R_03b_heatmap_correlation.png", width = 11, height = 9.5)
