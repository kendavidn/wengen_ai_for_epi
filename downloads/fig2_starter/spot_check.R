# Spot-checks you write YOURSELF, without AI help.
# The point is an independent second calculation, so don't copy code from the agent's notebook.
# Fill in the blanks (___), run line by line, and note the results in review.md.

library(tidyverse)
library(lme4)

d <- read_csv("data/raw/yaounde_covid_en.csv", show_col_types = FALSE)
nrow(d)

# 1. Count n and Pos for ONE row of Figure 2 --------------------------------
# Pick one row, e.g. Male, or BMI > 30. Apply the same exclusions as the agent did.
# Compare with the agent's table AND with the published figure.

d |>
  filter(___) |>
  summarise(n = n(), pos = sum(igg_result == "Positive"))


# 2. Fit ONE univariate model yourself ---------------------------------------
# Logistic regression with a household random intercept, one risk factor.

d_model <- d |>
  mutate(igg = as.integer(igg_result == "Positive"))

m <- glmer(igg ~ ___ + (1 | household_id), data = d_model, family = binomial)

exp(fixef(m))                          # odds ratios
exp(confint(m, method = "Wald"))       # 95% Wald confidence intervals


# 3. Your own check -----------------------------------------------------------
# Anything else you want to verify: a category boundary, a missing-value rule, a reference level.
