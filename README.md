# Eyelash Sofle firmware (nice!view version)

Custom ZMK firmware for my Eyelash Sofle: split, wireless, two nice!view screens,
nice!nano v2 controllers, rotary encoder on the left and a five-way switch in the middle.

Based on the vendor's own config ([a741725193/zmk-sofle](https://github.com/a741725193/zmk-sofle))
as it was in May 2026 (commit `72443a2`), on official ZMK v0.3.0. That's what the factory firmware
was built from: the vendor's unmodified config builds to within 20 bytes of the factory right-half file.
The vendor moved to a community ZMK fork in June 2026; that's deliberately not used here.

> Note: the vendor also sells an OLED version with its own repo (`zmk-sofle-oled`). Its firmware
> does **not** work on this keyboard: the screens stay blank.

The keymap follows [yal.cc's Sofle layout](https://yal.cc/sofle-keymap/#Aug24-edition).

## Layout

![Keymap](keymap-drawer/eyelash_sofle.svg)

The diagram above is redrawn automatically whenever the keymap changes (see *Building*).
Quick text version:

```
BASE
Esc   1  2  3  4  5                   6  7  8  9  0  BkSp
Tab   Q  W  E  R  T                   Y  U  I  O  P  \
Shift A  S  D  F  G                   H  J  K  L  ;  '
Ctrl  Z  X  C  V  B   (knob)          N  M  ,  .  /  ]/Shift
     GUI Alt Space [NAV] [Enter]   [Space] -  =  ←  →
                                 knob: volume, press = mute
                                 (NAV: scroll  SYS: RGB brightness)

NAV  (hold [NAV], the tilted thumb key next to Space on the left)
`     F1   F2   F3   F4   F5             F6        F7    F8    F9    F10
      F11  F12  Esc  PrtSc               CopyLine  Home  ↑     End   Del      PgUp
Caps  GUI  Alt  Ctrl Shft                CopyWord  ←     ↓     →     Replace  PgDn
      Undo Cut  Copy Pste Redo                     Ins   Play  Prev  Next
                          right thumbs:  SelWord← SelWord→   =     Word←  Word→

SYM  (hold [Enter], the tilted thumb key nearest the middle; tap it for Enter)
      !  @  #  $  %                      ^  &  *  ~  `
      -  _  [  (  {                      }  )  ]  =  +
      <  >  |  \  "                         :     ?

SYS  (hold [NAV] and [Enter] together)
~     BT0  BT1  BT2  BT3  BT4            F6  F7  F8  F9  F10
Unlk  BTClr ClrAll                               F11 F12  _   +
      USB  BLE                           RGB EFF BRI BRD  {   }
      Reset     Boot                     HUE SAT Reset Off Boot
```

### Special keys

| Key | Tap | Hold |
|---|---|---|
| Left thumb, tilted, nearest the middle | Enter | Symbols layer |
| Bottom-right | `]` | Right Shift |

Both use "balanced" timing: if you press another key *and let go of it* while still holding,
you get the hold behaviour, even if you were quick. A quick tap on its own is the tap
behaviour. Timings live in `config/eyelash_sofle.keymap` (`tapping-term-ms`, `quick-tap-ms`).

### Macros (NAV layer)

| Key | Does |
|---|---|
| Copy line | Home, Shift+End, Ctrl+C |
| Copy word | Selects the word under the cursor, Ctrl+C |
| Replace word | Selects the word under the cursor, Ctrl+V |

Studio is locked: press **Unlk** (SYS layer) before connecting ZMK Studio.

### Combos

| Press together | Does |
|---|---|
| Both Shift keys | **Caps Word**: CAPS until the next space/punctuation, then turns itself off |
| Q + S + Z (hold 2 s) | Soft off (deep sleep). Any reset wakes it |

The five-way switch in the middle is arrows + Enter on BASE, and moves the mouse on the other layers.

## Screens

- **Left:** ZMK's standard nice!view status: battery, connection, Bluetooth profile, current layer, typing speed.
- **Right:** battery and connection, plus a custom picture (`boards/shields/nice_view_custom/art/synthwave.png`).

### Changing the right-screen picture

1. Make a **68 px wide × 140 px tall, black-and-white** PNG, drawn upright as you see it on the
   keyboard (black = ink, white = background). The screen is mounted sideways; the script rotates it for you.
   `art/make_art.py` is the script that drew the current one, if you want to tweak it.
2. Convert it to code:
   ```
   cd boards/shields/nice_view_custom/art
   python png_to_c.py my-picture.png ../widgets/art.c
   ```
   (needs `pip install pillow`)
3. Commit, let GitHub build, flash the **right** half only.

## Repo layout

| Path | What it is |
|---|---|
| `config/eyelash_sofle.keymap` | The keymap: all layers, the Enter/Symbols key, combos, encoder |
| `config/eyelash_sofle.conf` | Settings for both halves: sleep, RGB, debounce, display |
| `config/west.yml` | Dependencies, each pinned to an exact commit |
| `build.yaml` | Which `.uf2` files GitHub Actions builds |
| `boards/arm/eyelash_sofle/` | Hardware definition (matrix, pins, encoder, lights). Copied from the vendor; rarely touched |
| `boards/shields/nice_view_custom/` | Copy of ZMK's nice!view screen code with my picture on the right half |
| `keymap_drawer.config.yaml`, `keymap-drawer/` | Settings and output for the layout diagram |
| `zephyr/module.yml` | Tells the build to look in `boards/` for the board definition |
| `firmware/original/` | The factory `.uf2` files. Flash these to go back to how it came |
| `firmware/latest/` | Builds of this repo made by hand before GitHub was set up. Once Actions is running, use its builds instead |

## Building

> **First-time setup:** move `github-build-workflow.yml` to `.github/workflows/build.yml` and
> `github-draw-workflow.yml` to `.github/workflows/draw.yml` before your first push (they couldn't
> be written there directly). Without them GitHub won't build or draw anything.
> The draw workflow commits the updated diagram back, so it needs
> *Settings → Actions → General → Workflow permissions → Read and write*.

Push to GitHub. The **Build ZMK firmware** action runs on every push and produces a
`firmware.zip` artifact containing:

- `eyelash_sofle_left.uf2`
- `eyelash_sofle_right.uf2`
- `settings_reset.uf2`

You can also start it by hand: Actions → Build ZMK firmware → Run workflow.

The **Draw keymap** action redraws `keymap-drawer/eyelash_sofle.svg` whenever the keymap changes.

## Flashing

Do one half at a time, with a USB cable plugged into that half:

1. Double-tap the reset button on the half. A USB drive appears.
2. Drag the matching `.uf2` onto the drive. It disconnects by itself when done.
3. Repeat for the other half.

**After the first flash of this firmware**, the keymap you saved earlier in ZMK Studio
still overrides the new keymap file. Open ZMK Studio, connect, then use the device menu
(click the keyboard name at the top) → **Restore Stock Settings**. Studio edits made
after that are fine; just remember they live on the keyboard, not in this repo.

**After flashing a firmware that reorders layers** (SYM and SYS swapped places in Nov 2026),
do the same **Restore Stock Settings** if you have Studio edits saved, or they'll land on the wrong layers.

**If the halves stop talking to each other** or something gets stuck: flash
`settings_reset.uf2` to **both** halves, then flash left and right again, then re-pair
Bluetooth on your computer (remove the old "Eyelash Sofle" entry first).

## Plan

- [x] **Phase 1 – reproduce:** vendor build setup, my layout, Studio on
- [x] **Phase 2 – keymap extras:** `]`/Shift key, Enter/Symbols timing, yal-style NAV layer with
      Copy line / Copy word / Replace word, word-jump thumbs, media keys, Caps Word combo
- [x] **Phase 3 – screens:** custom synthwave picture on the right screen
- [x] **Phase 4 – extras:** 30-minute sleep, commented settings file, auto-drawn keymap diagram

Ideas for later: home-row mods, tuning the hold/tap timings after a few weeks of use,
showing layer names on the left screen in a bigger font.
