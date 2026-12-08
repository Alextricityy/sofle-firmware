---
name: flash-firmware
description: Change the Eyelash Sofle firmware and get it onto the keyboard - edit the keymap or settings, push, wait for the "Build ZMK firmware" action, download the .uf2 files, pull the [Draw] commit, flash the right half(s), restore Studio settings when layers moved, and cut a release. Also the recovery path (settings_reset). Use for "change a key", "flash the keyboard", "new firmware", "the halves won't connect", "release the firmware".
---

# Flash the Sofle firmware

There is no local build: GitHub Actions builds everything (`build.yaml` → left, right, settings_reset).
Alex flashes by hand; you prepare the files and tell him exactly which half needs what.

## 1. Change

- Keymap, combos, hold-taps, encoder: `config/eyelash_sofle.keymap`. Settings: `config/eyelash_sofle.conf`
  (keep the "vendor default was …" comments). Right-screen picture: `boards/shields/nice_view_custom/art/`.
- Rows 0-3 have 13 positions, the thumb row 12: positions 0-12, 13-25, 26-38, 39-51, 52-63 (combos use these).
- Layers stay `BASE 0, NUM 1, NAV 2, SYM 3, SYS 4`, then the three `reserved` Studio layers last. Moving a layer
  means Studio edits land on the wrong layer: say so, and do step 5.
- Update `README.md` (the layer and hold-tap tables, combos) in the same change.

## 2. Build

Work on a branch and open a PR (the build runs on the PR and the push):

```bash
git switch -c <topic> && git commit -am "<what changed>" && git push -u origin <topic>
gh pr create --fill
run=$(gh run list --workflow "Build ZMK firmware" --branch <topic> -L 1 --json databaseId --jq '.[0].databaseId')
gh run watch "$run" --exit-status        # about 5 minutes
```

A failed build: `gh run view "$run" --log-failed | tail -60`. Devicetree errors name the line in the keymap.
The **Draw keymap** action commits an updated `keymap-drawer/eyelash_sofle.svg` back to the branch for keymap changes:
`git pull` before the next commit.

## 3. Download

```bash
dir="$SCRATCH/sofle-$run"; gh run download "$run" -n firmware -D "$dir"; ls -l "$dir"
```

`$SCRATCH` is the session scratchpad. Never write builds into `firmware/` (`firmware/original/` is the factory restore path).

## 4. Flash (Alex does the button presses)

Which halves:
- keymap, combos, behaviours, encoder → **left only** (the left half is central; the keymap lives there)
- `eyelash_sofle.conf`, `boards/` → **both**
- right-screen picture → **right only**

For each half, with USB plugged into **that** half: double-tap its reset button. A drive called `NICENANO` appears.
Copy the matching `.uf2` onto it (`eyelash_sofle_left.uf2` / `eyelash_sofle_right.uf2`); it disconnects by itself.
You can do the copy once Alex says the drive is there: in PowerShell, `Get-Volume -FileSystemLabel NICENANO` gives
the drive letter. Don't copy to any other drive.

## 5. ZMK Studio restore (layers moved, or the first flash of a build)

Studio edits saved on the keyboard override the keymap file. If layers were added, removed or reordered, or a
change "doesn't work" after flashing: ZMK Studio → **Unlk** on SYS first → connect → device menu (the keyboard
name) → **Restore Stock Settings**.

## 6. Merge and release

After Alex has tried it: merge the PR, pull. For a version worth keeping, tag it and the **Release firmware**
action publishes the `.uf2` files as a GitHub Release:

```bash
git switch main && git pull && git tag v1.x.y && git push origin v1.x.y
```

## Recovery

Halves won't talk to each other, or something is stuck: flash `settings_reset.uf2` to **both** halves, then the
left and right files again, then in Windows remove the old "Eyelash Sofle" Bluetooth entry and pair again.
Back to stock: the files in `firmware/original/`.
