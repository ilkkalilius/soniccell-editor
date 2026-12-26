# SonicCell Editor

A performance editor for the Roland SonicCell that runs in the browser and needs **no driver**.

Roland's editor and Mac drivers for the SonicCell were made for much older systems. This page talks to the synth directly over USB from Chrome, so the module can be edited from a current Mac again. Configuring SonicCell through it's own menu and small screen was pain. Now the pretty useless SonicCell is valid hardware again!  I published this in case someone else still is using this and does not have Windows XP available. 

![The editor with a preset loaded](docs/screenshot.png)

## What it does

- Edits all 16 parts live: sound, channel, level, pan, key range, chorus, reverb, output, mute and solo
- Builds layers and splits
- Reads sound names from your own unit, including user sounds and SRX boards, and lets you search them
- Saves and loads setups as files
- Loads presets and drum beats from plain text files that you can edit
- Plays beats on the SonicCell's drum kits while you play your keyboard

It is one HTML file. There is nothing to install or build.

## Quick start

1. Download this repository (**Code > Download ZIP**) and unzip it.
2. Turn on the SonicCell in Performance mode and connect it to the computer by USB.
3. Open `index.html` in Chrome.
4. Click **Connect over USB** and choose the SonicCell.
5. Click **Presets folder…** and choose the `presets` folder.

See the [user guide](docs/user-guide.md) for the rest.

## What has been tested

| System | Status |
|---|---|
| Mac, Chrome, USB | Works on a real SonicCell |
| MIDI interface (MIDI IN and OUT) | Built in, not tested on hardware |
| Windows, Linux | Not tested |
| Safari, Firefox | Not supported: no WebUSB |

If you try another combination, please open an issue and say how it went. Include the text from **Connection report** at the bottom of the page.

## Good to know

- Edits go to the synth's temporary memory. Nothing is stored in the SonicCell until you use Write on the unit.
- Effect types and effect parameters can't be edited yet. They are kept when you save and load a setup.
- USB carries MIDI only. Sound comes from the SonicCell's own outputs.

## Documentation

- [User guide](docs/user-guide.md)
- [Preset and beat file formats](docs/file-formats.md)
- [How it talks to the SonicCell](docs/protocol.md)

## Contributing

Presets, beats, bug reports and test results are all welcome. Please run the tests before sending a change; see [tests](tests/README.md).

## License and trademarks

[MIT](LICENSE). This is an independent project, not affiliated with or endorsed by Roland. Roland and SonicCell are trademarks of their owner. Song and artist names in presets only describe the style a preset is meant for.
