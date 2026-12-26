# User guide

## Connect

1. Save any unsaved work on the SonicCell with Write.
2. Put the unit in Performance mode. It starts in this mode. To switch, hold **[MIDI INST]** and press **[PART VIEW]**.
3. Connect USB, open `index.html` in Chrome and click **Connect over USB**.

The editor reads the current performance and shows its 16 parts. Only one page can use the synth at a time.

Your keyboard plays the parts whose channel matches the channel it sends on. The included presets use channel 1.

## Edit parts

- **On / M / S:** receive MIDI, mute, solo.
- **Sliders:** changes are heard at once. Double-click a slider to reset it.
- **Sounds tab:** pick a sound for the selected part. Click **Read sound names from synth** once to see names instead of numbers. It takes a few minutes and borrows part 16 while it runs. The names stay in this browser. **Save names** also puts them in a file, in the presets folder if it is open. Another browser or computer picks that file up from the folder when it has no names yet, or use **Load names…**.
- **Part settings tab:** transpose, octave, filter, envelope, mono/poly, bend range.
- **Undo:** steps back through your changes.

## Layers and splits

Open the **Layer / split** tab, tick two or more parts and choose a channel. Then click **Layer across all keys**, or enter split points such as `C3, C5` and click **Split the keyboard**. The lowest part number gets the lowest keys. You can also drag the ends of the bars above the on-screen keyboard.

## Presets

Click **Presets folder…** and choose the `presets` folder, then pick from **Load a preset**. Parts shown with a red **M** are extras: bring them in while you play.

**Save setup** adds your version to the same folder and never overwrites a file. Loading a preset replaces all 16 parts but keeps the current effect types.

## Beats

Choose a beat and click **Play beat**. Drums use a free part on their own channel, so your keyboard doesn't trigger them. The beat stops when you load a preset or use Undo.

## Keys on the computer keyboard

| Key | Action |
|---|---|
| 1–9 | Mute or unmute parts 1–9 |
| B | Start or stop the beat |
| V | Next beat variation, at the next bar |
| F | Play a fill |

## Where changes are kept

| Action | Result |
|---|---|
| Editing | Temporary memory in the synth, lost when you change performance or switch off |
| Write on the unit | Stored in the SonicCell |
| Save setup | A file on your computer |

A setup file stores which sound each part uses, not edits made inside the sound. Save edited sounds as user patches on the unit.

## If something goes wrong

| Problem | Try |
|---|---|
| The SonicCell is not in the USB list | Another cable or port, and check that the unit is on |
| "Another page or app is using the SonicCell" | Close other editor tabs and the connection test |
| Connected, but the synth does not answer | Performance mode; Receive Exclusive on in the System settings |
| The keyboard makes no sound | Check that the keyboard's channel matches the part's channel |
| Anything else | Open `tools/connection-test.html`, which only reads, and copy its report into an issue |
