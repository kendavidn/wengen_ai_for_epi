# Brief: Figure 2

Source: Nwosu, Fokam et al. (2021). SARS-CoV-2 antibody seroprevalence and associated risk factors
in an urban district in Cameroon. *Nature Communications* 12:5851.
https://doi.org/10.1038/s41467-021-25946-0 (CC BY 4.0). The text below is quoted from the paper.

## Figure legend

> **Fig. 2 Risk factor analysis for crude IgG seropositivity n = 966.** Based on logistic models with
> household random intercepts. Box-whisker plot indicates odds ratio and 95% confidence interval.
> Asterisks indicate significance at a 0.05 alpha level. Five individuals were dropped due to missing
> covariables. Recent contact indicates contact since March 1, 2020. Variables that were found not to be
> significant at a 0.30 alpha level, and which were not controlled for in the multivariable regression,
> include: presence of comorbidities, breadwinner status, adherence to social distancing rules,
> household neighbourhood and presence of children in the household. BMI body mass index, n number of
> individuals, Pos positive, OR odds ratio, CI confidence interval.

The figure is a table with one row per category and these columns: n, Pos., % Pos., univariate OR
(95% CI), multivariate OR (95% CI), and a forest plot of the multivariate ORs. Rows are grouped under:
Sex; Age; BMI group; Contact with international traveler; Contact with COVID case; Number of household
members.

## Methods (statistical analysis)

> For the seropositivity risk factor analysis, we used logistic regression models with household random
> intercepts to account for within-household clustering. The following risk factors were analysed: sex,
> age (categorized as 5–14, 15–29, 30–44, 45–64 or 65+ years), highest education level (no formal
> instruction, primary, secondary, university, doctorate), BMI group (<18.5, 18.5–24.9, 25–30 or
> >30 kg/m²), contact with an international traveller since March 1, 2020 (recent contact, no contact or
> unsure about contact), contact with a suspected or confirmed COVID-19 case since March 1, 2020
> (recent contact, no contact or unsure about contact), presence of comorbidities (combining
> hypertension, respiratory illness, diabetes, tuberculosis, HIV, cardiovascular illness and/or "other
> illnesses", which were not explicitly listed in the questionnaire), whether or not the respondent was
> the breadwinner, adherence to social distancing rules ("Yes", "No" or "Partly"), location of the
> household (one of nine neighbourhoods), number of household members, and whether or not there were
> children in the household. Each variable was first analysed in a univariate model. A Wald Chi-square
> test was then carried out on each univariate model, and all variables below a relaxed p-value cut-off
> of 0.30 were entered into the multivariable analysis (p values were not corrected for
> multiple-hypothesis testing). This full multivariate model was presented. Individuals with missing
> covariables were not included in the regression analysis.

## About the data

`data/raw/yaounde_covid_en.csv` is a public, de-identified English-language subset of the survey
(971 participants, one row per participant). The antibody results are in `igg_result` and `igm_result`.
Symptoms (`symp_*`) and contacts (`contact_*`) refer to the period since 1 March 2020.
Some variables used in the paper (for example adherence to social distancing) are not in this subset.
