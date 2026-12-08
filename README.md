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

**Just want the firmware?** Download the `.uf2` files from the latest
[Release](../../releases/latest) and see *Flashing* below. To make it your own, see *Using this config*.

## Layout

![Keymap](keymap-drawer/eyelash_sofle.svg)

The diagram above is redrawn automatically whenever the keymap changes (see *Building*).
Quick text version:

```
BASE
Esc   1  2  3  4  5                   6  7  8  9  0  BkSp (Shift: Del)
Tab   Q  W  E  R  T                   Y  U  I  O  P  \
Shift A  S  D  F  G                   H  J  K  L  ;  '
Ctrl  Z  X  C  V  B   (knob)          N  M  ,  .  /  ]/Shift
     GUI Alt Space [NAV] [Enter]   [Space] -  =  ←  →
  home-row mods (hold): A=GUI S=Alt D=Ctrl F=Shift   J=Shift K=Ctrl L=Alt ;=GUI
                                 knob: volume, press = mute
                                 (NAV: scroll, press = middle click
                                  SYS: RGB brightness, press = RGB on/off)

NUM  (toggle: G on SYS; press G again to leave)
                                         *   7  8  9  -
                        [G = off]        /   4  5  6  +
                                         0   1  2  3  .
                          right thumbs:  0   .

NAV  (hold [NAV], the tilted thumb key next to Space on the left)
`     F1   F2   F3   F4   F5             F6        F7    F8    F9    F10
      F11  F12  Esc  PrtSc               CopyLine  Home  ↑     End   Del      PgUp
Caps  GUI  Alt  Ctrl Shft                CopyWord  ←     ↓     →     Replace  PgDn
      Undo Cut  Copy Pste Redo                     Ins   Play  Prev  Next
                          right thumbs:  SelWord← SelWord→  RClick  Word←  Word→

SYM  (hold [Enter], the tilted thumb key nearest the middle; tap it for Enter)
      !  @  #  $  %                      ^  &  *  ~  `
      -  _  [  (  {                      }  )  ]  =  +
      <  >  |  \  "                         :     ?

SYS  (hold [NAV] and [Enter] together)
~     BT0  BT1  BT2  BT3  BT4            F6  F7  F8  F9  F10
Unlk  BTClr ClrAll BL  BL-  BL+                  F11 F12  _   +
      USB  BLE            NUM            RGB EFF BRI BRD  {   }
      Reset     Boot                     HUE SAT Reset Off Boot
                          right thumbs:  Desk← Desk→ TaskView Snip Lock
```

(BL = per-key backlight on/off, BL-/BL+ = dimmer/brighter. Desk←/→ = previous/next
virtual desktop, Snip = Win+Shift+S screenshot, Lock = Win+L.)

### Special keys

| Key | Tap | Hold |
|---|---|---|
| Left thumb, tilted, nearest the middle | Enter | Symbols layer |
| Bottom-right | `]` | Right Shift |
| A S D F | the letter | GUI, Alt, Ctrl, Shift |
| J K L ; | the letter | Shift, Ctrl, Alt, GUI |
| Backspace | Backspace | (with Shift held) Delete |

All of these use "balanced" timing: if you press another key *and let go of it* while still holding,
you get the hold behaviour, even if you were quick. A quick tap on its own is the tap
behaviour. Timings live in `config/eyelash_sofle.keymap` (`tapping-term-ms`, `quick-tap-ms`).

**Home-row mods** have extra guards so fast typing doesn't trigger modifiers:
- If you pressed any key in the last 150 ms (you're mid-word), it's always the letter.
- Only a key on the *other* hand (or a thumb key) makes it a modifier early. For a same-hand
  shortcut (Ctrl+A with D), hold the mod a little longer (280 ms), or use the mods on NAV.

If you get stray modifiers while typing, raise `tapping-term-ms` or `require-prior-idle-ms`
in `hm_l`/`hm_r`. If the mods feel slow, lower `tapping-term-ms`.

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
| E + D (one finger, top + home row) | Esc |
| I + K (one finger, top + home row) | Delete the previous word (Ctrl+Backspace) |
| Q + S + Z (hold 2 s) | Soft off (deep sleep). Any reset wakes it |

E+D and I+K only work on BASE and not mid-word (no other key in the last 150 ms),
so typing never triggers them.

### ZMK Studio layers

The firmware has three empty spare layers. They're hidden until you add a layer in ZMK Studio,
so you can try out a new layer live without rebuilding. Like all Studio edits they live on
the keyboard, not in this repo. If a Studio layer turns out to be useful, copy it into the keymap file.

The five-way switch in the middle is arrows + Enter on BASE, and moves the mouse on the other layers.

## Screens

- **Left:** ZMK's standard nice!view status: battery, connection, Bluetooth profile, typing speed,
  and the current layer. The layer name is bigger than stock, and any layer other than BASE shows
  inverted (on a solid bar), so you can see when NUM is still toggled on (`widgets/status.c`).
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
| `boards/shields/nice_view_custom/` | Copy of ZMK's nice!view screen code (used by both halves): my picture on the right, bigger layer name on the left |
| `.github/workflows/` | GitHub Actions: build the firmware, redraw the layout diagram |
| `keymap_drawer.config.yaml`, `keymap-drawer/` | Settings and output for the layout diagram |
| `zephyr/module.yml` | Tells the build to look in `boards/` for the board definition |
| `firmware/original/` | The factory `.uf2` files. Flash these to go back to how it came (see *Credits*) |
| `.claude/skills/` | Notes for Claude Code: the edit → build → flash routine (`flash-firmware`) |
| `LICENSE` | MIT |

## Building

> **First-time setup:** the draw workflow commits the updated diagram back, so it needs
> *Settings → Actions → General → Workflow permissions → Read and write*.
> After it runs, `git pull` before your next change to pick up its commit.

Push to GitHub. The **Build ZMK firmware** action runs on every push and produces a
`firmware.zip` artifact containing:

- `eyelash_sofle_left.uf2`
- `eyelash_sofle_right.uf2`
- `settings_reset.uf2`

You can also start it by hand: Actions → Build ZMK firmware → Run workflow.
Artifacts need a GitHub login to download and expire after 90 days.

**Releases:** push a version tag (`git tag v1.1.0; git push origin v1.1.0`) and the **Release firmware**
action builds the same files and publishes them as a GitHub Release, which anyone can download and which
doesn't expire.

The **Draw keymap** action redraws `keymap-drawer/eyelash_sofle.svg` whenever the keymap changes.

## Flashing

Get the `.uf2` files from the latest [Release](../../releases/latest) (or a build's `firmware.zip`).
Do one half at a time, with a USB cable plugged into that half:

1. Double-tap the reset button on the half. A USB drive appears.
2. Drag the matching `.uf2` onto the drive. It disconnects by itself when done.
3. Repeat for the other half.

**After the first flash of this firmware**, the keymap you saved earlier in ZMK Studio
still overrides the new keymap file. Open ZMK Studio, connect, then use the device menu
(click the keyboard name at the top) → **Restore Stock Settings**. Studio edits made
after that are fine; just remember they live on the keyboard, not in this repo.

**After flashing a firmware that reorders layers** (SYM and SYS swapped places in Nov 2026;
NUM was inserted as layer 1 in late Nov 2026, moving NAV/SYM/SYS up by one),
do the same **Restore Stock Settings** if you have Studio edits saved, or they'll land on the wrong layers.

**If the halves stop talking to each other** or something gets stuck: flash
`settings_reset.uf2` to **both** halves, then flash left and right again, then re-pair
Bluetooth on your computer (remove the old "Eyelash Sofle" entry first).

## Using this config

For an Eyelash Sofle with **nice!view** screens (not the OLED version):

1. Fork this repo (or *Use this template*). Builds run in GitHub Actions; nothing to install.
2. Allow the diagram workflow to push: *Settings → Actions → General → Workflow permissions → Read and write*.
3. Edit `config/eyelash_sofle.keymap` (layers, combos, hold-taps) and `config/eyelash_sofle.conf` (sleep, lights,
   Bluetooth power). Comments in both explain each choice.
4. Push, download `firmware.zip` from the Actions run, flash each half.
5. Optional: replace the right-screen picture (see *Changing the right-screen picture*).

ZMK Studio works on the left half (press **Unlk** on SYS first), so small keymap changes don't need a rebuild.

## Credits

- [ZMK](https://zmk.dev) (MIT), pinned to v0.3.0. `boards/shields/nice_view_custom/` is adapted from ZMK's
  nice!view shield; files keep their original copyright headers.
- The board definition (`boards/arm/eyelash_sofle/`) comes from the vendor's config,
  [a741725193/zmk-sofle](https://github.com/a741725193/zmk-sofle), itself based on Darryl deHaan's MIT-licensed Sofle
  definition. The vendor's repo has no licence of its own.
- `firmware/original/` holds the firmware the keyboard shipped with, kept as the way back to stock. The vendor doesn't
  publish these files; they are unmodified ZMK builds of the vendor's config at commit `72443a2`.
- Layout: [yal.cc's Sofle keymap](https://yal.cc/sofle-keymap/). Diagram: [keymap-drawer](https://github.com/caksoylar/keymap-drawer).
- Everything else here is MIT (see `LICENSE`).

## Plan

- [x] **Phase 1 – reproduce:** vendor build setup, my layout, Studio on
- [x] **Phase 2 – keymap extras:** `]`/Shift key, Enter/Symbols timing, yal-style NAV layer with
      Copy line / Copy word / Replace word, word-jump thumbs, media keys, Caps Word combo
- [x] **Phase 3 – screens:** custom synthwave picture on the right screen
- [x] **Phase 4 – extras:** 30-minute sleep, commented settings file, auto-drawn keymap diagram

- [x] **Phase 5 – more extras:** GitHub Actions live, backlight dims and sleeps, right/middle
      click, per-layer knob press, Shift+Backspace = Delete, Windows shortcuts on SYS, E+D / I+K
      combos, Studio spare layers, home-row mods, NUM layer, bigger layer name on the left screen

- [x] **Phase 6 – ready to share:** MIT licence and credits, releases from version tags, stale hand-made builds
      removed, a `flash-firmware` routine for Claude Code

Ideas for later: tuning the home-row mod and hold/tap timings after a few weeks of use.
