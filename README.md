# Generative AI for Epidemiology Researchers: course site

Swiss Epidemiology Winter School, Wengen, 21–23 January 2027. Live site: <https://kendavidn.github.io/wengen_ai_for_epi/>

A Quarto website, rendered to `docs/` and served by GitHub Pages (Settings → Pages → `main` branch, `/docs` folder).

## Layout

```
index.qmd             the home page and only navigation: sessions, embedded slide PDFs, exercise links
setup.qmd             before you arrive
exercises/*.qmd       one page per exercise; images in exercises/images/
slides/               <key>.pptx (not committed) + <key>.pdf (published)
downloads/            zips students download; folders next to them are their sources
style.css             the only styling: slide embeds and exercise rows
instructor/           answer keys, reference data, to-do list (not committed)
```

## Common tasks

```bash
scripts/render_slides.sh     # after editing a deck: re-renders every PPTX newer than its PDF
scripts/build_zips.sh        # after editing downloads/fig2_starter or downloads/vaers_participants
quarto preview               # or: quarto render
```

To show a deck: `<iframe class="deck" src="slides/KEY.pdf" loading="lazy"></iframe>` (use `../slides/` from an exercise page).
To link an exercise from the home page: `[Title](exercises/name.qmd){.ex}`.

## Cheat sheets

Each exercise and each lecture except the introduction has an interactive A4 cheat sheet in `cheatsheets/`. The content lives in `scripts/build_cheatsheets.py`. After editing, run `python3 scripts/build_cheatsheets.py`, then `bash scripts/check_cheatsheets.sh` to confirm that each sheet prints on one page, then `quarto render`.

## Model selection deck

`slides/lecture-model-selection.pptx` is built by `scripts/decks/lecture-model-selection.js` (pptxgenjs). You can edit the PPTX directly in PowerPoint instead.
