# File formats

All files are JSON. Put them anywhere in the presets folder, up to two folders deep. The file name is the name shown in the menu.

## Preset

```json
{
 "format": "soniccell-preset",
 "version": 1,
 "title": "Piano and strings",
 "name": "PianoStrings",
 "beat": "Slow ballad",
 "parts": [
  {"sound": "Rich Grand", "bank": "Preset A", "number": 1, "channel": 1, "level": 112, "reverb": 45},
  {"sound": "Warm Strings", "bank": "Preset C", "number": 51, "channel": 1, "level": 48, "low": "C3", "muted": true}
 ]
}
```

`name` is shown on the synth and is cut to 12 characters. `beat` is optional and is the file name of a beat without `.json`. Up to 16 parts are allowed, and unused parts are switched off.

| Part field | Values | If left out |
|---|---|---|
| `bank` | `Preset A`–`Preset G`, `User 1`, `User 2`, `GM`, `Preset drums`, `User drums`, `GM drums`, `SRX n`, `SRX drums n` | required |
| `number` | 1–128 | required |
| `sound` | Expected name. The editor warns if the synth loads another sound | no check |
| `channel` | 1–16 | 1 |
| `level` | 0–127 | 100 |
| `pan` | -64–63 | 0 |
| `chorus`, `reverb` | 0–127 | 0 |
| `low`, `high` | Notes such as `C3` or `F#4` | whole keyboard |
| `muted` | `true` or `false` | `false` |
| `transpose` | -48–48 semitones | 0 |
| `octave` | -3–3 | 0 |
| `fine` | -50–50 | 0 |
| `bend` | 0–24 semitones | as in the sound |
| `cutoff`, `resonance`, `attack`, `decay`, `release` | -64–63 | 0 |

In `SRX n`, `n` is the bank number the editor shows after reading names from the synth.

## Beat

```json
{
 "format": "soniccell-beat",
 "version": 1,
 "bank": "Preset drums",
 "kit": "StandardKit1",
 "number": 5,
 "tempo": 92,
 "level": 88,
 "reverb": 20,
 "beatsPerBar": 4,
 "stepsPerBeat": 4,
 "swing": 50,
 "variations": {
  "A": {"kick": "X...|....|x...|....", "snare": "....|X...|....|X...", "hat": "x.o.|x.o.|x.o.|x.o."}
 },
 "fill": {"snare": "....|X...|..x.|xxxx"}
}
```

Each line is one drum:

- `X` accent, `x` normal, `o` soft, `.` rest
- Spaces and `|` are ignored
- A line must be one or more full bars: `beatsPerBar` × `stepsPerBeat` steps each

`tempo` is 40–220. `swing` is 50 (straight) to 75. `fill` is optional.

**Drum names:** `kick` `stick` `snare` `clap` `lowtom` `floortom` `midtom` `hitom` `hat` `pedal` `open` `crash` `splash` `ride` `bell` `tambourine` `cowbell` `bongohi` `bongolow` `congamute` `congahi` `congalow` `cabasa` `maracas` `claves`. A MIDI note number also works, for example `"58"`.

## Sound names

Made by **Save names**. If the browser has no names, the newest such file in the presets folder is loaded when the folder is opened.

```json
{
 "format": "soniccell-sounds",
 "version": 1,
 "sounds": [
  {"bank": "Preset A", "number": 1, "name": "Rich Grand", "category": "Acoustic piano"}
 ]
}
```

`bank` and `number` are written as in presets. `category` is optional.

## Setup

Files made by **Save setup** have the format `soniccell-setup`. They hold the performance's memory blocks as hexadecimal text, including effect settings, and are not meant for editing by hand.
