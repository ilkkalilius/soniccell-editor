# Notes for Claude Code

Browser-based performance editor for the Roland SonicCell synthesizer. It uses WebUSB, with Web MIDI as an alternative.

- `index.html` is the whole app: HTML, CSS and JavaScript. Keep it a single file with no build step and no external requests, so that users can open it from disk.
- `presets/` and `presets/beats/` hold the user-editable files. Formats: `docs/file-formats.md`.
- `docs/protocol.md` explains USB and SysEx. `tools/connection-test.html` is a standalone, read-only check.
- `tests/fake-soniccell.js` simulates the synth. Run the tests as described in `tests/README.md` after every change to `index.html` or `presets/`.

Rules:

- The simulator is not the real synth. Say clearly when something hasn't been tried on hardware.
- Only write to temporary memory (addresses starting with `10` or `11`). Don't write to System or stored user memory.
- Read settings before changing them, and keep bytes whose meaning is unknown.
- Update the docs when a feature or a file format changes.
