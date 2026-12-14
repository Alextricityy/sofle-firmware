# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

A ZMK user-config repo for an Eyelash Sofle split keyboard (nice!nano v2 controllers, two nice!view screens, encoder on the left, five-way switch in the middle). It holds config and board/shield definitions, not ZMK itself. `README.md` is the user-facing doc (layout, flashing, recovery) and should be kept in sync when the keymap or behaviour changes.

Pinned to **official ZMK v0.3.0** (`config/west.yml`, exact commit). The vendor later moved to a community ZMK fork; that is deliberately not used. Don't bump ZMK or switch forks without being asked. The vendor's OLED firmware/repo (`zmk-sofle-oled`) is not compatible with this hardware.

## Building

There is no local build setup; builds happen in GitHub Actions.

- `build.yaml` defines the build matrix (left, right, settings_reset). `.github/workflows/build.yml` uses ZMK's reusable `build-user-config.yml@v0.3.0` and outputs `firmware.zip`.
- The draw workflow (keymap-drawer v0.23.0) regenerates `keymap-drawer/eyelash_sofle.svg` and commits it back whenever `config/*.keymap`, `config/*.json` or `keymap_drawer.config.yaml` changes. Don't hand-edit the SVG or `keymap-drawer/eyelash_sofle.yaml`. The job can push to the repo, so its reusable workflow is pinned to the commit behind the v0.23.0 tag, not the tag: to upgrade, change the commit and `install_version` together.
- `release.yml` builds the same matrix on a `v*` tag and publishes the `.uf2` files as a GitHub Release (the permanent, public download; Actions artifacts expire after 90 days and need a login). `build.yml` runs on branch pushes only, so a tag doesn't build twice.
- `firmware/original/` holds factory `.uf2` files (the restore path). Don't overwrite them. (The old hand-made builds in `firmware/latest/` were removed in Dec 2026.)
- The edit → build → flash routine is the `flash-firmware` skill (`.claude/skills/flash-firmware/SKILL.md`).

## Public repo

The repo is public. Commits use the GitHub noreply address (history was rewritten to it in Dec 2026); keep it that way (`git config user.email` is set in this clone). Don't commit anything personal (other machines, home network, email). Code copied from ZMK or the vendor keeps its copyright header; the README's *Credits* section lists where things came from.

## Architecture

**Left vs right halves are built differently** (see `build.yaml`). Both use shield `nice_view_custom` from this repo, which compiles different code per role:
- Left = central: `widgets/status.c` (ZMK's stock status screen, modified to draw a bigger, inverted-when-not-BASE layer name), plus the `studio-rpc-usb-uart` snippet with `CONFIG_ZMK_STUDIO=y`.
- Right = peripheral: a custom picture.

`zephyr/module.yml` sets `board_root: .` so ZMK finds `boards/arm/eyelash_sofle/` (the vendor hardware definition: matrix, pins, encoder, LEDs; rarely touched) and `boards/shields/nice_view_custom/`.

**`nice_view_custom`** is a copy of ZMK's nice!view shield. `CMakeLists.txt` compiles `widgets/status.c` for central/non-split builds (the left half) and `widgets/art.c` + `widgets/peripheral_status.c` for the peripheral. `widgets/art.c` is generated: edit the PNG (68×140, upright, 1-bit) and run `python png_to_c.py <png> ../widgets/art.c` from `art/` (needs Pillow). The script rotates the image to the 140×68 buffer. `art/make_art.py` draws the current `synthwave.png`.

**Keymap** (`config/eyelash_sofle.keymap`): layers are `BASE 0, NUM 1, NAV 2, SYM 3, SYS 4`, then three `status = "reserved"` empty layers for ZMK Studio, which must stay last. NUM (toggled) sits just above BASE so NAV/SYM/SYS still work while it's on. SYS is a conditional tri-layer on NAV+SYM, so it must stay numbered above both. Reordering layers means Studio-saved edits land on the wrong layers until "Restore Stock Settings". Each binding row has a center column for the five-way switch: 13 keys per row for rows 0–3, 12 in the thumb row. That gives key positions 0–12, 13–25, 26–38, 39–51, 52–63, which is what combo `key-positions` refer to (e.g. Q=14, S=28, Z=40; left Shift=26, left Ctrl=39, ]/right Shift=51). Custom hold-taps (`lt_sym`, `mt_rshift`, home-row mods `hm_l`/`hm_r` with opposite-hand `hold-trigger-key-positions` from the `KEYS_L`/`KEYS_R`/`KEYS_MID`/`THUMBS` defines; all "balanced" flavor), mod-morph `bkspc_del`, macros (`copy_line`, `copy_word`, `replace_word`), combos, the conditional layer, per-layer encoder `sensor-bindings` (`scroll_enc`, `rgb_enc`) are all in this one file. `config/eyelash_sofle.json` is the physical layout used by keymap-drawer.

**Settings**: `config/eyelash_sofle.conf` applies to both halves (sleep, RGB, backlight, debounce, BT power). Comments mark where values differ from the vendor defaults; keep that convention.

**ZMK Studio caveat**: keymap edits saved on the keyboard via Studio override the repo's keymap until "Restore Stock Settings", so a correct keymap change can appear not to work after flashing.
