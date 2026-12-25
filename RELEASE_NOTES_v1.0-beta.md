# Medarot Dual: Kabuto Ver. English Translation — v1.0-beta (updated 2026-12-25)

English fan translation for **Medarot Dual: Kabuto Ver.** (Nintendo 3DS, Japan, title ID `000400000009EF00`). By StepPhone of the StepHackerZ.

## Update 2026-12-25

This replaces the earlier v1.0-beta ZIP (2026-12-20 and the first 2026-12-25 build). If you downloaded the patch before, download it again and replace the old files.

- **Fixed:** selecting Female on the Enlistment Form now shows the default name `Nami` (it showed garbled characters before).
- **Fixed:** the girl route dialogue and partner Medabot name are correct from the Enlistment Form through the opening exam and tutorial. The earlier build had rebuilt only one of the three script text-bank offsets (bank A) and left the girl (bank B) and alternate (bank C) offsets stale; all 79 scripts now have all three offsets rebuilt.
- **Fixed:** speaker nameplates now show normal-width ASCII names. The yellow nameplate font atlas (`MedarotACT_FontS`) was extended with ASCII glyphs in the original font and colours, and the partner nameplate strings in `code.bin` are normal ASCII (`Metabee`, `Rokusho`). Before this, the `Metabee` nameplate showed wide fullwidth spacing.
- **Whole-game gender-specific audit:** all 79 scripts (27,950 records, all three text banks) and 21 `IdxRes_*.dat` text files were compared with the Japanese originals. 36 English lines were corrected: neutral player addresses where the English had added `Madam`, `sir` or `Mr.` (Shirayuri butler scenes, MMF guard lines, tournament announcements, random encounter lines) and girl-bank mistranslations.
- Replaced the last 13 dynamic Medabot-name tokens in dialogue with literal `Metabee`.
- Checked in Azahar 2127.1.1: Enlistment Form (Female shows `Nami`), opening exam dialogue, tutorial introduction of `Metabee`, simulator task, Enji incident, Rogue Medabot battle and the post-battle dialogue through the return home, with working yellow speaker nameplates (Yoshino, Nami, Kohaku, Metabee). The remaining girl-route scenes (including partner naming) and all bank B/C text are static-checked (all 27,950 records, all three banks, zero offset mismatches).

## Download

**Medarot-Dual-Kabuto-English-v1.0-beta.zip** (5,226,915 bytes)

SHA-256: `c3e6386ed51803b5cf7905a6cec6fbbd8fcfb049e75248574edd5b6d31a189b0`

Ready-to-install LayeredFS mod package (396 file replacements in `romfs`, including the 2 new nameplate font files, plus a patched `exefs/code.bin`). No ROM or builder needed. Use your own Japanese game.

## Quick install (Azahar)

1. Close Azahar and extract the ZIP. You get one folder: `000400000009ef00`.
2. Right-click **Medarot Dual - Kabuto Ver.** in Azahar and choose **Open Mods Location**.
3. Copy the `000400000009ef00` folder into that `mods` folder (merge and replace if it already exists).
4. Start Azahar and launch the Japanese game. The StepHackerZ boot splash confirms the patch is active.

Full steps for Azahar and Luma3DS, update/uninstall and troubleshooting are on the [project page](https://stepphone.github.io/medarot-dual-kabuto-english/) and in the [README](https://github.com/StepPhone/medarot-dual-kabuto-english#readme).

## In this release

- Story, battle, tutorial, menu, mail, mission, Medarotch app and staff-credit text in English (79 `Script_*.dat` + 21 `IdxRes_*.dat` files).
- 281 translated graphics textures, 13 text box layout (`.bjae`) updates, English ROCKET COMPANY boot logo.
- 2 nameplate font files (`MedarotACT_FontS.jtex`, `MedarotACT_FontS.bin`): the original yellow nameplate font extended with ASCII glyphs.
- `code.bin` English strings for prompts, battle messages, menus and default names, with the default protagonist name lookup fixed (Female default `Nami`) and ASCII partner nameplate names (`Metabee`, `Rokusho`).
- StepHackerZ credits card composited with the Rocket Company and Jupiter logos on the boot splash.
- Package extras: `FILES.txt` (per-file uninstall list), `SHA256SUMS.txt`, `verification.json`.

## Test status and known issues

- Checked in Azahar 2127.1.1 on Windows: boot splash, title, save/load, opening story, Medabot Setup tutorial, Medarotch apps, menus, battles, results.
- Female protagonist (2026-12-25): Enlistment Form Female default name, opening exam dialogue, tutorial partner introduction, simulator task, Enji incident, Rogue Medabot battle and post-battle dialogue through the return home verified in Azahar, including the yellow speaker nameplates. The remaining girl-route scenes (including partner naming) and the alternate-route bank B/C text are static-checked only (all 27,950 records, all three banks, zero offset mismatches; whole-game gender audit of all scripts and IdxRes text).
- Two tutorial help pages (Buddy List and Rankings) are translated and static-checked but were not reached on screen.
- Not tested: physical 3DS with Luma3DS, full playthrough, local wireless/online play, game update 1.1.
- Only Kabuto Ver. is supported (not Kuwagata Ver. or Medarot Girls Mission).
- Staff-credit names include approximate romanizations.
- Save states made before installing the patch can keep old data; start the game normally and load an in-game save.

Report problems on the [issues page](https://github.com/StepPhone/medarot-dual-kabuto-english/issues) with a screenshot, patch version and emulator or hardware details. Do not upload game files.
