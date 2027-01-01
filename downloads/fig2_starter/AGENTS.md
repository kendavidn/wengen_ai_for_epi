# AGENTS.md

Instructions for any AI agent working in this folder. Read this file before doing anything else.

## Project

Reproduce Figure 2 (risk factors for IgG seropositivity) of Nwosu et al. (2021),
Nature Communications 12:5851, from the raw survey data. The brief is in `notes/figure2_brief.md`.

## Folders

- `data/raw/`: raw data. Read-only. Never edit, move or overwrite these files.
- `data/derived/`: any cleaned or intermediate data you create.
- `outputs/`: figures and tables.
- `notes/`: the brief, and my notes.

## How to work

- Work in R, in the Quarto notebook `analysis.qmd`. Render it after each change and read the rendered output to check your work.
- Use the tidyverse and lme4. Ask before installing any other package.
- After every filter, join or recode, print the number of rows.
- Add `stopifnot()` checks for every assumption you rely on (e.g. IDs are unique, categories add up to the total).
- Keep a decision log: a table at the end of the notebook listing every judgment call, why you made it, and the alternative you rejected.
- Do not search for the paper's code or the published figure. Work only from the brief and the data.
- When a definition in the brief is ambiguous, stop and ask me instead of guessing.

## Git

- Commit after each working step with a short, clear message.
- Never rewrite history or force-push.
