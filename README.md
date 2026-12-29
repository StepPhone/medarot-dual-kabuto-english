# Medarot Dual: Kabuto Ver. — English Translation

By **StepPhone of the StepHackerZ**. **Patch v1.1-beta — updated 2026-12-29 (apron and shirt textures added).**

An unofficial English fan translation for the Japanese Nintendo 3DS game **Medarot Dual: Kabuto Ver.** (メダロットDUAL カブトVer.), title ID **000400000009EF00** (product code CTR-P-AQVJ).

The patch is a LayeredFS mod package: it adds English text, English graphics and small code patches on top of your own Japanese game. It does not modify or include the game ROM. No ROM, CIA, update, emulator or save file is included.

## Download

Get the patch from the [v1.1-beta release](https://github.com/StepPhone/medarot-dual-kabuto-english/releases/tag/v1.1-beta) or from the [downloads folder](downloads/):

**[Download Medarot-Dual-Kabuto-English-v1.1-beta.zip](https://github.com/StepPhone/medarot-dual-kabuto-english/releases/download/v1.1-beta/Medarot-Dual-Kabuto-English-v1.1-beta.zip)**

| File | SHA-256 |
| --- | --- |
| `Medarot-Dual-Kabuto-English-v1.1-beta.zip` (5,404,754 bytes) | `ede2e339437589e90f32cd162b46721543c9d1952146c136fdb2ddea75476c2b` |

The checksum is also in [downloads/SHA256SUMS.txt](downloads/SHA256SUMS.txt). Package verification data is in [verification.json](verification.json).

The automatic GitHub "Source code" ZIP files are the repository itself, not the patch. Use the download above.

## English screenshots

<a href="screenshots/parts-tutorial.png"><img src="screenshots/parts-tutorial.png" alt="Parts tutorial" width="48%"></a> <a href="screenshots/equipped-legs.png"><img src="screenshots/equipped-legs.png" alt="Equipped legs" width="48%"></a>

<a href="screenshots/samurai-stats.png"><img src="screenshots/samurai-stats.png" alt="Samurai stats" width="48%"></a> <a href="screenshots/tiger-stats.png"><img src="screenshots/tiger-stats.png" alt="Tiger stats" width="48%"></a>

<a href="screenshots/robottle-bustup-chicory.png"><img src="screenshots/robottle-bustup-chicory.png" alt="Robattle battle caption: Ouch! Honestly! (Chicory)" width="48%"></a>

## What you need

- Your own copy of the Japanese game **Medarot Dual: Kabuto Ver.** (Nintendo 3DS, title ID `000400000009EF00`).
- **Azahar** (tested with 2127.1.1 on Windows) or another Citra/Lime3DS/Azahar-based emulator (not tested), **or** a modded 3DS with **Luma3DS** (not tested on hardware).
- The Japanese base version of the game. Game update 1.1 was not tested with this patch.

Back up your saves before you install anything. Installing or removing this patch does not edit your saves.

## Install in Azahar

1. Close Azahar completely.
2. Extract `Medarot-Dual-Kabuto-English-v1.1-beta.zip`. You get one folder named `000400000009ef00` with `exefs`, `romfs` and `FILES.txt` inside it.
3. In Azahar, right-click **Medarot Dual - Kabuto Ver.** in the game list and choose **Open Mods Location**.
   - If your build does not show this option, open the **File** menu, choose **Open Azahar Folder**, then open `load/mods/`. Create the `mods` folder if it does not exist.
4. Copy the extracted `000400000009ef00` folder into that `mods` folder.
   - If `mods/000400000009ef00` already exists (for example from an older patch), open it and copy the new `exefs` and `romfs` folders inside, then replace the old files.
5. Start Azahar and launch the Japanese game.

The files must end up here:

```
Azahar user folder/load/mods/000400000009ef00/exefs/code.bin
Azahar user folder/load/mods/000400000009ef00/romfs/...
```

On Windows the Azahar user folder is `C:\Users\<you>\AppData\Roaming\Azahar`.

Do not load a save state that you made before installing the patch: a save state keeps the old game data in memory and can show old text or fail. Start the game normally and load an in-game save.

## Install on a 3DS with Luma3DS

Physical 3DS hardware was **not tested** with this patch. These steps follow the standard Luma3DS game patching layout (LayeredFS).

1. Make sure Luma3DS game patching is on. Hold **Select** while you power on the 3DS to open the Luma3DS config. Check that **Enable game patching** is enabled; press **A** on it only if it is off. Press **Start** to save and reboot.
2. Back up your save (for example with Checkpoint), then power off the 3DS.
3. Extract `Medarot-Dual-Kabuto-English-v1.1-beta.zip` and copy the `000400000009ef00` folder to `sd:/luma/titles/`. Create the `titles` folder if it does not exist.
4. Move `code.bin` out of the `exefs` folder into the title folder, so it sits next to `romfs`:
   - From: `sd:/luma/titles/000400000009ef00/exefs/code.bin`
   - To: `sd:/luma/titles/000400000009ef00/code.bin`
   - Then delete the empty `exefs` folder. Luma3DS reads `code.bin` from the title folder, not from an `exefs` subfolder.
5. Put the SD card back and launch the Japanese game from the HOME menu.

The files must end up here:

```
sd:/luma/titles/000400000009ef00/code.bin
sd:/luma/titles/000400000009ef00/romfs/...
```

## How to check that the patch is active

When the patch loads, the boot splash shows the StepHackerZ card on the top screen and the Rocket Company and Jupiter logos on the bottom screen. Then the opening movie plays and the title screen shows the English logo and **Touch to Start**.

If you still see the plain Japanese game, check that the folder names are exact: `000400000009ef00` (digits only, lowercase letters only in `exefs` and `romfs`) and that `romfs` contains files such as `Script_Area010.dat` and `TitleU_CorpLogo1.jtex`.

## Update or uninstall

Close the game or emulator first. Mods do not change the game or your save files.

- **Update:** download the new ZIP and repeat the install steps, replacing the old files.
- **Uninstall in Azahar:** delete `load/mods/000400000009ef00/`. Delete only this title's folder; keep the folders of other games.
- **Uninstall on 3DS:** delete `sd:/luma/titles/000400000009ef00/`.
- If you keep other mods for this title, use `FILES.txt` inside the ZIP to remove only the files that belong to this patch.

## Included in this patch

- **Text (100 data files):** all 79 `Script_*.dat` story scripts and 21 `IdxRes_*.dat` text files: story scenes, battle text, tutorials, menus, mail, missions, Medarotch apps and staff credits.
- **Graphics (296 textures):** interface screens, battle and menu labels, Medarotch apps, tutorial cards, mission screens, item and part textures, 36 letter/name atlas textures, the title logo textures and the 4 staff roll textures.
- **Nameplate font (2 `MedarotACT_FontS` files):** the original yellow speaker-nameplate font atlas (`MedarotACT_FontS.jtex`) and its glyph table (`MedarotACT_FontS.bin`), extended with ASCII glyphs in the original font and colours so every English speaker name renders at normal width.
- **Text box layouts (13 `.bjae` files):** widened or re-fitted text boxes so the English lines fit.
- **Code (`exefs/code.bin`):** English strings for prompts, battle messages, menus and default names; ASCII partner nameplate names (`Metabee`, `Rokusho`); English ROCKET COMPANY boot logo texture.
- **Boot splash:** StepHackerZ credits card composited with the Rocket Company and Jupiter logos.

Some textures in the package, such as the Kuwagata title variants, are not shown by the Kabuto version.

## Test status and known issues

- Static validation passed for all 79 script files, all graphics textures and the `code.bin` edits. The release ZIP was checked file by file against the deployed build: every file hash matches.
- The patch was played and checked in Azahar 2127.1.1 on Windows: boot splash, title screen, save/load screens, opening story, Medabot Setup tutorial, Medarotch apps, menus, battles, results screens and the StepHackerZ boot splash.
- Female protagonist (update 2026-12-25): checked in Azahar that the Enlistment Form shows the default name `Nami` when Female is selected, and that the girl route opening exam, tutorial dialogue, partner Medabot introduction (`Metabee`), simulator task, Enji incident, Rogue Medabot battle and post-battle dialogue through the return home display correctly, with compact yellow speaker nameplates (Yoshino, Nami, Kohaku, Metabee). The partner-naming scene after the MMF team selection was not reached in this run. All 79 scripts were rebuilt with correct bank A/B/C text offsets and whole-game audited against the Japanese originals (27,950 records, all three banks; 353 girl-bank and 190 alternate-bank overrides present; 36 gender-specific or mistranslated lines corrected); boss and late-game bank B/C dialogue remains static-checked only.
- Two help pages in `IdxRes_Tutorial.dat` (the Buddy List and Rankings pages) are translated and static-checked, but they were not reached during testing. They were not seen on screen.
- A full playthrough from start to ending was not done.
- Local wireless and online play were not tested.
- Physical 3DS hardware with Luma3DS was not tested.
- Game update 1.1 was not tested; use the base version.
- Some staff-credit names use approximate romanizations.
- Only **Kabuto Ver.** is supported. **Kuwagata Ver.** and **Medarot Girls Mission** are different games and are not supported.

## Report an issue

[Open an issue](https://github.com/StepPhone/medarot-dual-kabuto-english/issues) with the patch version, emulator version or hardware, the screen or location in the game, steps to reproduce the problem and a screenshot. Say if you loaded an in-game save, a new game or a save state. Do not upload ROMs, CIA files, keys or extracted game files.

## Credits

Translation, tooling and boot splash artwork: **StepPhone of the StepHackerZ**. AI tools assisted the translation and scripting. [Support StepPhone](https://ko-fi.com/stepphone).

Original game and artwork belong to their respective rights holders: © 2013 Rocket Co., Ltd. / Imagineer Co., Ltd. This is an unofficial fan project and is not affiliated with or endorsed by the rights holders.

Also see my other patches: [Zoids Wild Infinity Blast](https://github.com/StepPhone/zoids-wild-infinity-blast-translation), [Zoids Battle Colosseum](https://github.com/StepPhone/zoids-battle-colosseum-english), [Zoids Dash](https://github.com/StepPhone/zoids-dash-english), [Monster Farm DS](https://github.com/StepPhone/monster-farm-ds-english), [Dragon Tamer: Sound Spirit](https://github.com/StepPhone/dragon-tamer-sound-spirit-english), [Snack World](https://github.com/StepPhone/snack-world-jp-english-patch) and [Sanrio Timenet](https://github.com/StepPhone/sanrio-timenet-kako-english).
