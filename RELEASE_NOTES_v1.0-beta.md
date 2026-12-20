# Medarot Dual: Kabuto Ver. English Translation — v1.0-beta

First public release of the English fan translation for **Medarot Dual: Kabuto Ver.** (Nintendo 3DS, Japan, title ID `000400000009EF00`). By StepPhone of the StepHackerZ.

## Download

**Medarot-Dual-Kabuto-English-v1.0-beta.zip** (5,197,251 bytes)

SHA-256: `e5196bf7d8057f675988be5b9211002028c002126b7d0d85c7be1cb1315120a0`

Ready-to-install LayeredFS mod package (394 file replacements in `romfs` plus a patched `exefs/code.bin`). No ROM or builder needed. Use your own Japanese game.

## Quick install (Azahar)

1. Close Azahar and extract the ZIP. You get one folder: `000400000009ef00`.
2. Right-click **Medarot Dual - Kabuto Ver.** in Azahar and choose **Open Mods Location**.
3. Copy the `000400000009ef00` folder into that `mods` folder (merge and replace if it already exists).
4. Start Azahar and launch the Japanese game. The StepHackerZ boot splash confirms the patch is active.

Full steps for Azahar and Luma3DS, update/uninstall and troubleshooting are on the [project page](https://stepphone.github.io/medarot-dual-kabuto-english/) and in the [README](https://github.com/StepPhone/medarot-dual-kabuto-english#readme).

## In this release

- Story, battle, tutorial, menu, mail, mission, Medarotch app and staff-credit text in English (79 `Script_*.dat` + 21 `IdxRes_*.dat` files).
- 281 translated graphics textures, 13 text box layout (`.bjae`) updates, English ROCKET COMPANY boot logo.
- `code.bin` English strings for prompts, battle messages, menus and default names.
- StepHackerZ credits card composited with the Rocket Company and Jupiter logos on the boot splash.
- Package extras: `FILES.txt` (per-file uninstall list), `SHA256SUMS.txt`, `verification.json`.

## Test status and known issues

- Checked in Azahar 2127.1.1 on Windows: boot splash, title, save/load, opening story, Medabot Setup tutorial, Medarotch apps, menus, battles, results.
- Two tutorial help pages (Buddy List and Rankings) are translated and static-checked but were not reached on screen.
- Not tested: physical 3DS with Luma3DS, full playthrough, local wireless/online play, game update 1.1.
- Only Kabuto Ver. is supported (not Kuwagata Ver. or Medarot Girls Mission).
- Staff-credit names include approximate romanizations.
- Save states made before installing the patch can keep old data; start the game normally and load an in-game save.

Report problems on the [issues page](https://github.com/StepPhone/medarot-dual-kabuto-english/issues) with a screenshot, patch version and emulator or hardware details. Do not upload game files.
