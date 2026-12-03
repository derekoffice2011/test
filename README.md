# Jumpin Gym redesign sample (internal preview)

This repository is an **internal redesign sample for preview only**. It is not the live site [jumpingym.com](https://www.jumpingym.com/).

Preview: https://derekoffice2011.github.io/test/

此為內部重新設計樣本，只供預覽，並非正式已上線的 jumpingym.com。預覽網址：https://derekoffice2011.github.io/test/

The sample is static HTML, CSS, and JavaScript for reviewing layout, information architecture, and user flow. Links are relative so the GitHub Pages project site under `/test/` works. See `WEBSITE-FLOW.md`.

## Local preview

```bash
python3 -m http.server 8080
```

Then open http://127.0.0.1:8080/ .

Regenerate pages after updating `data/` or `build.py`:

```bash
python3 build.py
```
