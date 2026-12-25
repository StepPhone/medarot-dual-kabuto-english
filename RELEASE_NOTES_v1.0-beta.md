# Medarot Dual: Kabuto Ver. English Translation — v1.0-beta (updated 2026-12-25)

English fan translation for **Medarot Dual: Kabuto Ver.** (Nintendo 3DS, Japan, title ID `000400000009EF00`). By StepPhone of the StepHackerZ.

## Update 2026-12-25

This replaces the 2026-12-20 v1.0-beta ZIP. If you downloaded the patch before, download it again and replace the old files.

- **Fixed:** selecting Female on the Enlistment Form now shows the default name `Nami` (it showed garbled characters before).
- **Fixed:** the girl route dialogue and partner Medabot name are correct from the Enlistment Form through the opening exam and tutorial. The earlier build had rebuilt only one of the three script text-bank offsets (bank A) and left the girl (bank B) and alternate (bank C) offsets stale; all 79 scripts now have all three offsets rebuilt.
- Replaced the last 13 dynamic Medabot-name tokens in dialogue with literal `Metabee`.
- Checked in Azahar 2127.1.1: Enlistment Form (Female shows `Nami`), opening exam dialogue, and the tutorial introduction of `Metabee`. The rest of the girl route was static-checked (all 27,950 records, all three banks, zero mismatches).

## Download

**Medarot-Dual-Kabuto-English-v1.0-beta.zip** (5,200,434 bytes)

SHA-256: `140aeb253a940d3d36df2c28500ff832a694adb40659f2d723755f160b4347f3`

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
- `code.bin` English strings for prompts, battle messages, menus and default names, with the default protagonist name lookup fixed (Female default `Nami`).
- StepHackerZ credits card composited with the Rocket Company and Jupiter logos on the boot splash.
- Package extras: `FILES.txt` (per-file uninstall list), `SHA256SUMS.txt`, `verification.json`.

## Test status and known issues

- Checked in Azahar 2127.1.1 on Windows: boot splash, title, save/load, opening story, Medabot Setup tutorial, Medarotch apps, menus, battles, results.
- Female protagonist (2026-12-25): Enlistment Form Female default name, opening exam dialogue and tutorial partner introduction verified in Azahar. The remaining girl-route and alternate-route bank B/C text is static-checked only (offsets and tokens validated; no runtime playthrough of the whole route).
- Two tutorial help pages (Buddy List and Rankings) are translated and static-checked but were not reached on screen.
- Not tested: physical 3DS with Luma3DS, full playthrough, local wireless/online play, game update 1.1.
- Only Kabuto Ver. is supported (not Kuwagata Ver. or Medarot Girls Mission).
- Staff-credit names include approximate romanizations.
- Save states made before installing the patch can keep old data; start the game normally and load an in-game save.

Report problems on the [issues page](https://github.com/StepPhone/medarot-dual-kabuto-english/issues) with a screenshot, patch version and emulator or hardware details. Do not upload game files.
