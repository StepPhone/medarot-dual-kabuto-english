# Robottle battle caption (IdxRes_Medarotter_RobottleBustup, pool 349) — runtime proof

Captured in the running English build (Azahar 2127.1.1, LayeredFS overlay on) on
2026-12-28. Proof screenshot: [`screenshots/robottle-bustup-chicory.png`](../screenshots/robottle-bustup-chicory.png).

## What the screenshot shows

- **Top screen:** the damage-reaction caption bar at the bottom of the screen, with the
  speaker bustup on the right: **Chicory** (brown bob cut, blue hoodie, eyes shut, teeth
  clenched). The caption bar reads **`Ouch! Honestly!`** on one line. All glyphs are
  visible, the line ends well before the bar's right end, and nothing is cut off.
- **Bottom screen (in the full frame):** the Robattle TARGET screen, `alex` vs
  `Chicory — TARGET DOWN`, i.e. the caption fired as Chicory's Medabot went down. This
  confirms the line is the in-battle damage reaction, not a story or menu line.

The screenshot is the top screen cropped from the full 2576×1408 emulator frame
(1093×656, same size as the other gallery screenshots).

## Confirmed speaker and record evidence

File `romfs/IdxRes_Medarotter_RobottleBustup.dat` (987 slots, two text banks per slot):

| Item | Value |
|---|---|
| Record row | r = 22 (index 22 of the bustup table) |
| Record id / f1 / f2 | `id=28  f1=2  f2=4` |
| Stream A[186] | `きゃっ` → `Kyaa!` (short hurt grunt) |
| Stream B[349] | `いたいじゃないのっ、も～！` → `Ouch! Honestly!` |
| Bustup texture | `bu_219` — **Chicory Natsuno**, the client of Mission 02 "Practice Partner" (Kagome Elem.) |

The bustup drawn with this line is Chicory (`bu_219`). It is **not** Mugio (`bu_313`,
record index 30). The scene is the Mission 02 practice Robattle against Chicory, so
the speaker matches the scene.

## Final wording and layout

`いたいじゃないのっ、も～！` carries two beats: an indignant "that hurts!" and the
exasperated "Honestly!" / "Honestly, I say!". Both beats are kept.

The battle caption bar is a **single-line bar with a hard 17-character cap**; it
cannot show two lines, and text past the cap is cut. Measured with the engine advance
table: `That really hurt!` 130 px, `Honestly!` 78 px (two lines do not fit), and the
earlier clipped string `That hurt, you kn` (17 characters) measured 141 px right at
the cut point.

Final text: **`Ouch! Honestly!`** — 15 characters, one line, fits with margin:
`Ouch!` (pain complaint, same word used for `いたっ` in other pools), `Honestly!`
(the second beat). Recorded in `IdxRes_Medarotter_RobottleBustup.dat` slot 349
(stream B), in the Azahar overlay and in the release ZIP.

## How to rerun the route

Script: [`docs/rerun_pool349_route.py`](rerun_pool349_route.py). Window-relative
coordinates are for the tested 2576×1408 Azahar window (100% speed, side-by-side
layout); the script rescales them to the actual window size.

Prerequisite: English build (LayeredFS overlay on) with a save on Mission 02
"Practice Partner", at the Kagome Elem. track entrance just after arriving from the
City Map. Story route to that point (from Story/Data Load at the MMF mission
counter): counter talk → Momoka intro → Mission 02 → Accept **Yes** → registration
→ lobby → City Map (tap 1225 836) → Kagome Elem. → walk in.

1. **Field stage** — `python rerun_pool349_route.py --attach --stage field`
   - `hold LLEFT 0.9`, `hold LPAD 2.0` — in through the school gate and up the track.
   - The first "A Talk" there is Genki: `A`, then 2 pages (`A`, 1.5 s apart).
   - `hold LDOWN 0.22`, `hold LRIGHT 0.3`, `hold LPAD 0.07`, `hold LLEFT 0.22`,
     `hold LPAD 0.07` — this lands on the tile **directly below-left of Chicory**,
     facing up; the `A Talk` prompt appears.
   - `A` → Chicory's talk ("You're here, alex." …). 8 × `A` advances the dialogue,
     the 9th `A` selects **Robattle** → VS screen (alex vs Chicory) → Medabot Check.
   - `B` leaves Medabot Check → Robattle menu; tap **Start Robattle** (1286, 1162)
     twice (first tap highlights the button, second confirms) → Loading…
2. **Battle stage** — `python rerun_pool349_route.py --attach --stage battle`
   - Waits for the battle timer, then drives turns with `X/Y/A (+B)` and the D-pad.
   - When a Medabot is destroyed the HUD/timer disappears and the ticker bar shows;
     the script stops pressing keys, captures a frame burst and saves every frame
     with the red caption bar up as `bar_<n>.png` (full window).
   - Crop the top screen at `(743, 64, 1832, 717)` and resize to 1093×656 for a
     gallery screenshot.
   - The caption can also be triggered mid-battle by the same burst capture; one
     clean frame is enough.

## Files

- `screenshots/robottle-bustup-chicory.png` — proof screenshot, sha256
  `855a99f99f219b20e7a4800a49fd8a1d4a851c3636ebee7c49de54800ea3095c`.
- Release package: `downloads/Medarot-Dual-Kabuto-English-v1.0-beta.zip` (rebuilt
  2026-12-28, hash in `downloads/SHA256SUMS.txt` and `verification.json`).
- Source text: `IdxRes_Medarotter_RobottleBustup.dat` slot 349, stream B
  (`Ouch! Honestly!`), in the deployed overlay and in the ZIP.
