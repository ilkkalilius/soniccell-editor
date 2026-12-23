# How it talks to the SonicCell

Notes for developers. The official source is the MIDI Implementation section of Roland's SonicCell owner's manual.

## USB

The SonicCell is USB device `0582:00c2`. Its interfaces are vendor-specific, so the operating system doesn't treat it as a standard MIDI device, but the MIDI interface carries ordinary 4-byte USB-MIDI event packets.

| Interface | Class | Endpoints | Use |
|---|---|---|---|
| 0 | 255/2/2 | OUT 5, isochronous | Audio, not used here |
| 1 | 255/2/1 | IN 4, isochronous | Audio, not used here |
| 2, alternate 0 | 255/3/0 | OUT 3 and IN 2, bulk, 512 bytes | MIDI |
| 2, alternate 1 | 255/3/0 | OUT 3 bulk, IN 1 interrupt | MIDI, not used here |

These values come from a real unit. The editor finds the first interface with a non-isochronous endpoint in each direction, claims it with WebUSB and sends MIDI on cable 0.

## SysEx

```
Request  F0 41 dev 00 00 25 11  address(4)  size(4)  checksum F7
Data     F0 41 dev 00 00 25 12  address(4)  data...  checksum F7
```

`dev` is `10` by default. The checksum makes the sum of address, size or data, and checksum a multiple of 128. Addresses count in base 128.

| Address | Size | Block |
|---|---|---|
| `10 00 00 00` | `38` | Performance common: 12-character name, then solo |
| `10 00 02 00`, `08 00`, `0A 00` | `01 11` | Multi-effects 1, 2, 3 |
| `10 00 04 00` | `54` | Chorus |
| `10 00 06 00` | `53` | Reverb |
| `10 00 10 00`–`1F 00` | `0C` | MIDI settings, channels 1–16 |
| `10 00 20 00`–`2F 00` | `31` | Parts 1–16 |
| `10 00 60 00` | `58` | Controller |
| `11 00 00 00` + part × `00 20 00 00` | | Temporary patch; add `00 10 00 00` for a drum kit |

Sizes are hexadecimal. The part offsets used by the editor are listed in the constant `P` in `index.html`.

## Reading sound names

The synth has no command for listing sounds. The editor selects each sound on part 16, reads the first bytes of the temporary patch (name and category), then restores part 16. If the name doesn't change after a sound is selected, the editor checks against a known sound to tell duplicates from empty slots.

## Beat timing

A Web Worker keeps time, so beats continue when the page is in the background. All hits on a step go out in one USB transfer.
