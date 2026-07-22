# Spanish Phrases

Practice **medium** Spanish phrases (not tourist 101). Goal: **10 phrases a week**.

## Features

- **Real medium phrases** in current everyday usage (requests, work chat, plans, opinions, etc.)
- **Learn mode** — Spanish + English + **Listen** / **Slow** (browser Spanish TTS)
- **Test mode** (4 ways):
  1. Written: Spanish → English  
  2. Written: English → Spanish  
  3. Sound: hear Spanish → pick English  
  4. Sound: hear English → pick Spanish  
- **Weekly sets of 10** with progress (saved in `localStorage`)
- Mobile-friendly layout

## Run

Serve the folder (ES modules need `http://`):

```powershell
cd C:\Users\james\WebstormProjects\SpanishPhrases
python -m http.server 8790
```

Open **http://localhost:8790**

Or use WebStorm’s built-in preview.

## Project layout

```
SpanishPhrases/
  index.html
  css/styles.css
  src/app.js
  src/data/phrases.json
  scripts/build_real_phrases.py
  README.md
```

Regenerate phrase bank:

```powershell
python scripts/build_real_phrases.py
```

## Notes

- Phrase bank is **hand-curated real usage** (~440 lines), not template mash-ups. We can keep adding.
- Listening uses the device’s **Spanish** system voice (`es-ES` / `es-MX` if installed).
- **Slow** plays at reduced TTS rate when a phrase is hard to catch.
- Progress stays in the browser; clearing site data resets learned phrases.
