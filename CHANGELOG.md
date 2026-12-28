# Changelog

## v1.0-beta — update 2026-12-28

- **Battle dialogue clipping:** the Robottle bustup line (IdxRes_Medarotter_RobottleBustup, entry 349) was cut off on screen. It now reads "That really hurt! / Honestly!" on two lines, keeping both parts of the reaction. Measured width: "That really hurt!" 130 px, "Honestly!" 78 px. The earlier clipped text "That hurt, you kn" measured 141 px. Runtime screenshot of this line is not yet captured.
- Rebuilt the release ZIP, `SHA256SUMS.txt` and `verification.json`.

## v1.0-beta — update 2026-12-25

Fixes the female protagonist bug, the speaker-nameplate font and the remaining gender-specific dialogue, and republishes the v1.0-beta package.

- **Female default name:** selecting Female on the Enlistment Form now shows the default name `Nami` instead of garbled characters. The default-name lookup in `code.bin` was moved out of a zero region that the game overwrites at runtime.
- **Female-route dialogue and partner Medabot name:** all 79 `Script_*.dat` files now carry correct text-pool offsets for all three script text banks (record dwords d9/d10/d11; only d9 had been rebuilt before). This restores the girl route (bank B) and alternate-route (bank C) dialogue, including the partner Medabot introduction (`Metabee`).
- **Speaker nameplates:** the yellow speaker-nameplate font atlas (`MedarotACT_FontS.jtex` / `MedarotACT_FontS.bin`) is extended with ASCII glyphs in the original font and colours, and the partner nameplate strings in `code.bin` are now normal ASCII (`Metabee`, `Rokusho`). English speaker nameplates, including `Metabee`, render at normal width in the original yellow style (before, partner nameplates showed wide fullwidth spacing).
- **Whole-game gender-specific text audit:** all 79 scripts (27,950 records, all three text banks) and all 21 `IdxRes_*.dat` text files were compared with the Japanese originals. All 353 girl-bank (B) and 190 alternate-bank (C) overrides are present and translated. 36 English lines were corrected: neutral player addresses where the English had added `Madam`, `sir` or `Mr.` (Shirayuri butler scenes, MMF guard lines, tournament announcements, random encounter lines), and girl-bank mistranslations (`Momo.` for "Let's go back", `You couldn't come` for "I couldn't come", garbled lines in the Area220 and Area040 event scripts).
- Replaced the 13 remaining dynamic `<メダロット＊>` name tokens with literal `Metabee`.
- Package includes 2 new font files (`romfs/MedarotACT_FontS.jtex`, `romfs/MedarotACT_FontS.bin`): 396 file replacements in `romfs` plus `exefs/code.bin`.
- Rebuilt the release ZIP, `SHA256SUMS.txt` and `verification.json`.

## v1.0-beta — 2026-12-20

First public release.

- Package the deployed, runtime-tested English build as one ready-to-install LayeredFS ZIP (`Medarot-Dual-Kabuto-English-v1.0-beta.zip`) for Azahar and Luma3DS.
- Text: all 79 `Script_*.dat` story scripts and 21 `IdxRes_*.dat` text files in English, proofread, with the name-plate and tutorial clipping fixes.
- Graphics: 281 translated textures (interface, battle, Medarotch apps, tutorials, missions, letters/names, title and staff roll), 13 text box layout (`.bjae`) updates and the English ROCKET COMPANY boot logo.
- Code: `code.bin` string patches for prompts, battle messages, menus and default names.
- Boot splash: StepHackerZ credits card composited with the Rocket Company and Jupiter logos.
- Add `FILES.txt` (per-file uninstall list), `SHA256SUMS.txt` and `verification.json`.
- Known open items: two tutorial help pages (Buddy List and Rankings) were not reached on screen; Luma3DS hardware, online play, game update 1.1 and a full playthrough were not tested.
