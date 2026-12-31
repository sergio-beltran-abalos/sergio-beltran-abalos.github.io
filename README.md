# Sergio Beltran Abalos — engineering portfolio

Bilingual static site hosted on GitHub Pages. The Spanish page is at `/` and English at `/en/`.

## Edit and preview

Update the localized home-page content in `build_site.py` and the detailed project cases in `case_studies.py`, then run `python -B build_site.py` to regenerate the Spanish and English pages. The layout is in `styles.css`; `script.js` controls project filtering and clip playback. Each clip needs an `.mp4` and a matching `.webp` poster in `assets/`. Project evidence and social-sharing preview images are in `assets/`. The four one-page, public-facing CVs are in `cv/`, organized by specialization and language.

To preview locally, run `python -m http.server 8000` from this directory and open `http://localhost:8000/`. GitHub Pages publishes the contents of the `main` branch from the repository root.
