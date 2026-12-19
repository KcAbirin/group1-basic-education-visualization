# Scatterplot: elementary cohort survival rate vs Grade 6 NAT score (ggplot2).
#
# Research question 1: Do regions with higher cohort survival rates also have
# higher NAT scores, and which regions depart from this pattern?
#
# Only SY 2015-2016 and SY 2016-2017 have BOTH indicators for all 17 regions,
# so the chart has 34 points. NAT scores are compared within each school year
# (the test changed after SY 2014-2015), so each year gets its own colour and
# its own linear trend line.

source("r/common.R")
d <- load_data()

years <- names(YEAR_COLORS)

# 1. Keep the two school years that have both variables, drop any empty cells
data <- d$regions %>%
  filter(school_year %in% years) %>%
  filter(!is.na(csr_elementary), !is.na(nat_g6_overall))
stopifnot(nrow(data) == 34)

# 2. Pearson correlation per school year, shown in the legend
r_by_year <- data %>%
  group_by(school_year) %>%
  summarise(r = cor(csr_elementary, nat_g6_overall, method = "pearson"), .groups = "drop") %>%
  mutate(year_label = sprintf("SY %s (r = %.2f)", school_year, r))
data <- left_join(data, r_by_year, by = "school_year")
label_colors <- setNames(YEAR_COLORS[r_by_year$school_year], r_by_year$year_label)

# 3. Regions discussed in the interpretation get a text label
to_label <- tribble(
  ~region, ~school_year,
  "ARMM/BARMM", "2015-2016", "ARMM/BARMM", "2016-2017",
  "XIII - Caraga", "2015-2016", "XIII - Caraga", "2016-2017",
  "IV-A CALABARZON", "2016-2017", "VII - Central Visayas", "2016-2017"
)
labelled <- semi_join(data, to_label, by = c("region", "school_year"))

p <- ggplot(data, aes(csr_elementary, nat_g6_overall, colour = year_label, shape = year_label)) +
  # Linear trend line for each school year (no confidence band, to keep it readable)
  geom_smooth(method = "lm", formula = y ~ x, se = FALSE, linetype = "dashed", linewidth = 0.7) +
  geom_point(size = 3.2) +
  geom_text(data = labelled, aes(label = short_name), colour = "black",
            hjust = -0.12, vjust = -0.4, size = 3.6, show.legend = FALSE) +
  scale_colour_manual(values = label_colors, name = "School year") +
  scale_shape_manual(values = c(16, 15), name = "School year") +
  scale_x_continuous(expand = expansion(mult = c(0.03, 0.2))) +
  labs(
    title = "Elementary Cohort Survival Rate vs Grade 6 NAT Score, by Region",
    x = "Elementary cohort survival rate (%)",
    y = "Grade 6 NAT mean percentage score (%)",
    caption = paste("17 regions \u00d7 2 school years = 34 points. Dashed lines: linear fit per school year.", SOURCE_NOTE)
  ) +
  theme_g1() +
  theme(legend.position = c(0.02, 0.02), legend.justification = c(0, 0),
        legend.background = element_rect(fill = "white", colour = "#cccccc"))

save_plot(p, "R_01_scatterplot.png", width = 10, height = 6.5)
