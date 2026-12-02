# Contributing

## Branches

Use `cursor/<short-name>-93e3`. Open a PR into `main` (compare URL if the bot cannot create PRs). **Do not merge** without review unless Sonic explicitly asks.

## Checks

```bash
pip install -e ".[dev]"
dice validate --csv library/manifest.csv
dice demo --csv library/manifest.csv --profile club
pytest -q
```

## Docs

User-facing guides live in `docs/`. Keep `docs/synido-c16-map.md` and `m4l/c16_midi.py` / `showbrain.js` note numbers aligned.
