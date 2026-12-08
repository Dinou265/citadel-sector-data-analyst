# Citadel Sector Data Analyst: study guide (PWA)

Offline-capable study guide for the Sector Data Analyst assessment: SQL, pandas, Python, math (A-Z formulas), strategy for organising answers, and likely questions.

This repository holds the PWA shell: `manifest.webmanifest`, `sw.js` (service worker, offline cache), `pwa.js` (registers it), `icon.svg` and `make_pwa.py` (turns your study-guide HTML into `index.html` and creates the PNG icons).

## Finish the setup

1. Put the downloaded study-guide HTML (`citadel_prep_v4.html`) in a local clone of this repo.
2. Run `python3 make_pwa.py citadel_prep_v4.html`. It removes "Prep v4" from the name, adds the manifest and service-worker hooks, writes `index.html` and creates `icon-192.png` and `icon-512.png`.
3. Commit and push `index.html`, `icon-192.png` and `icon-512.png`. (Web upload works too: Add file > Upload files.)
4. Publish: Settings > Pages > Deploy from a branch > `main` / root.
5. Open the published URL on your phone or laptop and use Install / Add to Home Screen. After the first visit it works offline.

No Python? Rename the HTML to `index.html`, then add `<link rel="manifest" href="manifest.webmanifest">` before `</head>` and `<script src="pwa.js"></script>` before `</body>`.

## Notes

- Bump `CACHE` in `sw.js` (for example `citadel-v2`) whenever you change the content, so devices refresh.
- Service workers need HTTPS (GitHub Pages provides it) or `localhost`.
