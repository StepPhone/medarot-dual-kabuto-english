# Changelog

## v1.0-beta — update 2026-12-25

Fixes the female protagonist bug and republishes the v1.0-beta package.

- **Female default name:** selecting Female on the Enlistment Form now shows the default name `Nami` instead of garbled characters. The default-name lookup in `code.bin` was moved out of a zero region that the game overwrites at runtime.
- **Female-route dialogue and partner Medabot name:** all 79 `Script_*.dat` files now carry correct text-pool offsets for all three script text banks (record dwords d9/d10/d11; only d9 had been rebuilt before). This restores the girl route (bank B) and alternate-route (bank C) dialogue, including the partner Medabot introduction (`Metabee`).
- Replaced the 13 remaining dynamic `<メダロット＊>` name tokens with literal `Metabee`.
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
