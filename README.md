# Eyelash Sofle firmware (nice!view)

ZMK config for the Eyelash Sofle: split, wireless, nice!nano v2 controllers, two nice!view screens,
an encoder on the left and a five-way switch in the middle. Built on official ZMK v0.3.0, with a layout based on
[yal.cc's Sofle keymap](https://yal.cc/sofle-keymap/#Aug24-edition).

**Just want the firmware?** Get the `.uf2` files from the latest [Release](../../releases/latest) and see
[Flashing](#flashing).

> This is for the **nice!view** version only. The vendor's OLED firmware (`zmk-sofle-oled`) leaves these screens
> blank.

## Layout

![Keymap](keymap-drawer/eyelash_sofle.svg)

| Layer | How to get there |
|---|---|
| NAV: F-keys, arrows, editing, media, mouse clicks | Hold the tilted left thumb key next to Space |
| SYM: symbols | Hold the tilted thumb key nearest the middle (tap for Enter) |
| SYS: Bluetooth, USB/BLE, lights, reset, Windows shortcuts | Hold both of those thumb keys |
| NUM: numpad on the right | Tap G on SYS; tap G again to leave |

The knob does volume on BASE, scroll on NAV and RGB brightness on SYS; press it for mute, middle click and RGB
on/off. The five-way switch is arrows + Enter on BASE and moves the mouse on the other layers.

### Hold-taps

| Key | Tap | Hold |
|---|---|---|
| A S D F | letter | GUI, Alt, Ctrl, Shift |
| J K L ; | letter | Shift, Ctrl, Alt, GUI |
| Bottom-right | `]` | Right Shift |
| Backspace | Backspace | Delete (with Shift) |

All use "balanced" timing: press and release another key while holding and you get the hold. The home-row mods
are also always the letter if you typed something in the last 150 ms, and only a key on the other hand (or a
thumb) triggers them early; for a same-hand shortcut, hold a bit longer (280 ms). Timings are in `hm_l` / `hm_r`
in `config/eyelash_sofle.keymap`.

### Combos and macros

| Keys | Does |
|---|---|
| Both Shifts | Caps Word (caps until the next space or punctuation) |
| E + D | Esc (BASE only, not mid-word) |
| I + K | Delete previous word (BASE only, not mid-word) |
| Q + S + Z, hold 2 s | Soft off; any reset wakes it |
| Copy line / Copy word / Replace word (NAV) | Select the line or word, then copy or paste |

## Screens

- **Left:** ZMK's standard status screen with a bigger layer name, shown inverted on any layer but BASE.
- **Right:** battery, connection and a picture, `boards/shields/nice_view_custom/art/synthwave.png`.

To change the picture, draw a 68×140 black-and-white PNG (upright, as it looks on the keyboard), then:

```
cd boards/shields/nice_view_custom/art
python png_to_c.py my-picture.png ../widgets/art.c   # needs: pip install pillow
```

Commit, then flash the right half only.

## Building

Builds run in GitHub Actions; nothing to install locally.

- Every push builds `firmware.zip` (left, right and `settings_reset.uf2`) as a workflow artifact.
- A version tag (`git tag v1.1.0; git push origin v1.1.0`) publishes the same files as a Release.
- Changing the keymap redraws the diagram above and commits it back. In a fork, allow that under
  *Settings → Actions → General → Workflow permissions → Read and write*.

## Flashing

One half at a time, with USB plugged into that half:

1. Double-tap its reset button. A USB drive appears.
2. Copy the matching `.uf2` onto it. It disconnects when done.

**ZMK Studio** works on the left half: press **Unlk** on SYS, then connect. Studio edits are stored on the keyboard
and override the keymap you flash. After flashing a new keymap, especially one that reorders layers, use
Studio's device menu → **Restore Stock Settings**. Three spare layers are there for trying out new layers in
Studio.

**If the halves stop talking or something gets stuck:** flash `settings_reset.uf2` to both halves, flash left and
right again, then remove and re-pair "Eyelash Sofle" in Bluetooth.

**Back to stock:** the factory firmware is in `firmware/original/`.

## Using this config

Fork it, edit `config/eyelash_sofle.keymap` and `config/eyelash_sofle.conf` (both are commented), push, and flash
the build. The vendor hardware definition is in `boards/arm/eyelash_sofle/` and the screen code in
`boards/shields/nice_view_custom/`.

## Credits

- [ZMK](https://zmk.dev) (MIT). `boards/shields/nice_view_custom/` is adapted from ZMK's nice!view shield; files
  keep their original copyright headers.
- The board definition comes from the vendor's config, [a741725193/zmk-sofle](https://github.com/a741725193/zmk-sofle)
  (commit `72443a2`), itself based on Darryl deHaan's MIT-licensed Sofle definition. The vendor's repo has no licence.
- `firmware/original/` holds the firmware the keyboard shipped with: unmodified ZMK builds of that vendor commit,
  which the vendor doesn't publish.
- Layout: [yal.cc](https://yal.cc/sofle-keymap/). Diagram: [keymap-drawer](https://github.com/caksoylar/keymap-drawer).
- Everything else: MIT (see `LICENSE`).
