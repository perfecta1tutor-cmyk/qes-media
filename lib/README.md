# lib — shared QES frame-drawing helpers

- `base.py` — fonts, text/Arabic helpers, frame pipeline (renders with ffmpeg; expects `vo.wav` in the working folder).
- `chars.py` — character drawing (imports `base`).
- `recheck.py` — Whisper check of Quran text against `data/quran.json`.
- `wseg.py` — Whisper word timings for a wav (writes `<file>.words.json`).

Fonts load from `lib/fonts/` (override with env `QES_FONTS`). Run scripts with `lib/` on `PYTHONPATH`.
Needs: Pillow (with raqm), numpy, faster-whisper (recheck/wseg), ffmpeg.

Licences: fonts are SIL Open Font License 1.1 (see `fonts/OFL-*.txt`); `data/quran.json` is from the npm package quran-json, CC-BY-4.0 (see `data/quran-json-LICENSE.txt`).
