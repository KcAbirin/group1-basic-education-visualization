# Line plot: elementary cohort survival rate over time, by region (ggplot2).
#
# Research question 2: How did survival rates change in each region from
# SY 2015-2016 to SY 2020-2021, and did SY 2020-2021 differ?
#
# Seventeen lines in one chart cannot be read, so the regions are split into
# three panels by island group (facet_wrap). Each region is labelled at the
# end of its line, and the national rate is a dashed black reference line.

source("r/common.R")
d <- load_data()

YEARS <- c("2015-2016", "2016-2017", "2017-2018", "2018-2019", "2019-2020", "2020-2021")
Y_LOW <- 35
Y_HIGH <- 103

# 1. Keep the years with survival data; x is the position of the school year (ordered)
data <- d$regions %>%
  filter(school_year %in% YEARS, !is.na(csr_elementary)) %>%
  mutate(x = match(school_year, YEARS) - 1,
         island_group = factor(island_group, levels = ISLAND_ORDER))

# 2. The national line is repeated in every panel
nat <- d$national %>%
  filter(school_year %in% YEARS) %>%
  mutate(x = match(school_year, YEARS) - 1) %>%
  select(x, csr_elementary) %>%
  crossing(island_group = factor(ISLAND_ORDER, levels = ISLAND_ORDER))

# 3. End-of-line labels, nudged apart within each panel so they do not overlap
last_nat <- nat %>% filter(x == max(x)) %>% mutate(short_name = "Philippines", color = "#000000")
labels <- data %>%
  filter(school_year == YEARS[length(YEARS)]) %>%
  select(island_group, short_name, color, x, csr_elementary) %>%
  bind_rows(last_nat) %>%
  group_by(island_group) %>%
  mutate(label_y = spread_labels(csr_elementary, 2.6, Y_LOW, Y_HIGH - 1)) %>%
  ungroup()

p <- ggplot(data, aes(x, csr_elementary, group = short_name, colour = color)) +
  geom_line(linewidth = 0.9) +
  geom_point(size = 2) +
  geom_line(data = nat, aes(x, csr_elementary), inherit.aes = FALSE,
            colour = "black", linetype = "dashed", linewidth = 0.8) +
  geom_text(data = labels, aes(x = x + 0.12, y = label_y, label = short_name, colour = color,
                               fontface = ifelse(short_name == "Philippines", "bold", "plain")),
            hjust = 0, size = 4.2, inherit.aes = FALSE) +
  scale_colour_identity() +
  scale_x_continuous(breaks = 0:(length(YEARS) - 1), labels = short_year(YEARS),
                     limits = c(-0.3, length(YEARS) + 1.4)) +
  scale_y_continuous(limits = c(Y_LOW, Y_HIGH)) +
  facet_wrap(~island_group, nrow = 1) +
  labs(
    title = "Elementary Cohort Survival Rate by Region, SY 2015\u20132016 to SY 2020\u20132021",
    x = "School year", y = "Elementary cohort survival rate (%)",
    caption = paste("Dashed black line: Philippines (national rate).", SOURCE_NOTE)
  ) +
  theme_g1() +
  theme(text = element_text(size = 16), axis.text.x = element_text(angle = 40, hjust = 1))

save_plot(p, "R_02_lineplot.png", width = 16, height = 6.6)
