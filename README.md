# Sergio Beltran Abalos — engineering portfolio

Bilingual static site hosted on GitHub Pages. The Spanish page is at `/` and English at `/en/`.

## Edit and preview

Update the localized content in `build_site.py`, then run `python build_site.py` to regenerate both pages. The layout is in `styles.css`; `script.js` controls project filtering. Project photographs and public-facing CVs are in `assets/` and `cv/`.

To preview locally, run `python -m http.server 8000` from this directory and open `http://localhost:8000/`. GitHub Pages publishes the contents of the `main` branch from the repository root.
