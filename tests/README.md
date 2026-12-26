# Tests

The tests open the editor in a headless browser with a simulated SonicCell, so no hardware is needed.

```
python3 -m venv .venv
source .venv/bin/activate
pip install playwright
playwright install chromium
python tests/test_editor.py
```

They check connecting, reading, editing, undo, splits, saving, sound names, every preset and beat in `presets/`, and the beat player. They can't show how anything sounds or whether a real unit reacts the same way.
