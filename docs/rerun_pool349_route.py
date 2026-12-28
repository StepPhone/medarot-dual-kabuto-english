"""Rerun route: capture the Robottle battle caption (pool 349) in Medarot Dual: Kabuto Ver.

Reproduces the 2026-12-28 runtime proof (screenshots/robottle-bustup-chicory.png):
Mission 02 "Practice Partner" at Kagome Elem. -> Robattle against Chicory ->
during the battle, when one side's Medabot is destroyed, the damage-reaction
ticker on the top screen shows the caption of IdxRes_Medarotter_RobottleBustup
row 22 (id 28), stream B[349]: "Ouch! Honestly!".

Tested with Azahar 2127.1.1 on Windows at 100% speed, 2576x1408 window
(2.34x scale, side-by-side layout). Coordinates below are window-relative for
that size; rescale by (window width / 2576) if your window is a different size.

Requirements:
  - Windows, Python 3 with Pillow.
  - The English LayeredFS overlay enabled (Azahar: load/mods/000400000009ef00).
  - A save that already has Mission 02 accepted and reached the Kagome Elem.
    track, or a save at the MMF mission counter (the script plays the intro).

Usage:
  python rerun_pool349_route.py --exe "C:/Program Files/Azahar/azahar.exe" \
      --rom "path/to/Medarot Dual - Kabuto Ver. (Japan).3ds" --out ./pool349_capture
  python rerun_pool349_route.py --attach --out ./pool349_capture   # use a running game

Stages (run in order; each starts where the previous one ends):
  python rerun_pool349_route.py --attach --stage field  # talk to Chicory -> Robattle menu
  python rerun_pool349_route.py --attach --stage battle # fight and save ticker frames
  python rerun_pool349_route.py --attach --stage snap   # save one snapshot now

Prerequisite for --stage field: the game is in the field on the Kagome Elem.
track, standing at the track entrance just after arriving from the City Map
(Mission 02 "Practice Partner" accepted). The story route to that point is
listed in docs/pool349_runtime.md and in work/routes_medarot_dual_runtime.txt.

The script prints "bar ..." lines with the rank of the red ticker bar; a frame
is saved as out/bar_<n>.png (full window) when the bar is up. The proof frame is
the top-screen crop (x 743..1832, y 64..717 of the 2576x1408 window).
"""
import argparse
import ctypes
import os
import subprocess
import sys
import time
from ctypes import wintypes as w

from PIL import Image

u = ctypes.windll.user32
gdi = ctypes.windll.gdi32
u.SetProcessDPIAware()

VK = {'A': 0x41, 'B': 0x53, 'X': 0x5A, 'Y': 0x58, 'UP': 0x54, 'DOWN': 0x47,
      'LEFT': 0x46, 'RIGHT': 0x48, 'START': 0x4D, 'SELECT': 0x4E,
      'LPAD': 0x26, 'LDOWN': 0x28, 'LLEFT': 0x25, 'LRIGHT': 0x27}
DIRS = ('LDOWN', 'LLEFT', 'LDOWN', 'LRIGHT')
TITLE = 'Medarot Dual: Kabuto Ver.'


class BMI(ctypes.Structure):
    _fields_ = [('biSize', w.DWORD), ('biWidth', w.LONG), ('biHeight', w.LONG),
                ('biPlanes', w.WORD), ('biBitCount', w.WORD), ('biCompression', w.DWORD),
                ('biSizeImage', w.DWORD), ('biXPelsPerMeter', w.LONG), ('biYPelsPerMeter', w.LONG),
                ('biClrUsed', w.DWORD), ('biClrImportant', w.DWORD)]


def enum_windows():
    out = []

    def cb(h, l):
        pid = w.DWORD()
        u.GetWindowThreadProcessId(h, ctypes.byref(pid))
        if pid.value and u.IsWindowVisible(h):
            n = u.GetWindowTextLengthW(h)
            b = ctypes.create_unicode_buffer(n + 1)
            u.GetWindowTextW(h, b, n + 1)
            if b.value:
                out.append((h, pid.value, b.value))
        return True

    u.EnumWindows(ctypes.WINFUNCTYPE(w.BOOL, w.HWND, w.LPARAM)(cb), 0)
    return out


def find_window(exe=None, rom=None, timeout=90):
    t0 = time.time()
    proc = None
    while time.time() - t0 < timeout:
        if exe and proc is None:
            args = [exe] + ([rom] if rom else [])
            proc = subprocess.Popen(args)
        for h, pid, title in enum_windows():
            if 'Azahar' in title and (proc is None or pid == proc.pid):
                return h
        time.sleep(0.5)
    raise SystemExit('Azahar window not found')


def rect(h):
    r = w.RECT()
    u.GetWindowRect(h, ctypes.byref(r))
    return r.left, r.top, r.right - r.left, r.bottom - r.top


def activate(h):
    if u.GetForegroundWindow() != h:
        u.ShowWindow(h, 5)
        u.BringWindowToTop(h)
        time.sleep(0.15)
        u.SetForegroundWindow(h)
        time.sleep(0.15)


def capture(h):
    _, _, W, H = rect(h)
    hdc = u.GetWindowDC(h)
    mdc = gdi.CreateCompatibleDC(hdc)
    bmp = gdi.CreateCompatibleBitmap(hdc, W, H)
    gdi.SelectObject(mdc, bmp)
    u.PrintWindow(h, mdc, 2)
    bi = BMI()
    bi.biSize = ctypes.sizeof(BMI)
    bi.biWidth = W
    bi.biHeight = -H
    bi.biPlanes = 1
    bi.biBitCount = 32
    buf = ctypes.create_string_buffer(W * H * 4)
    gdi.GetDIBits(mdc, bmp, 0, H, buf, ctypes.byref(bi), 0)
    im = Image.frombuffer('RGBA', (W, H), buf, 'raw', 'BGRA', 0, 1).convert('RGB')
    gdi.DeleteObject(bmp)
    gdi.DeleteDC(mdc)
    u.ReleaseDC(h, hdc)
    return im


def key(h, name, hold_ms=120, gap=0.15):
    activate(h)
    vk = VK.get(name, name) if isinstance(name, str) else name
    u.keybd_event(vk, 0, 0, 0)
    time.sleep(hold_ms / 1000.0)
    u.keybd_event(vk, 0, 2, 0)
    time.sleep(gap)


def hold(h, name, sec):
    activate(h)
    vk = VK[name]
    u.keybd_event(vk, 0, 0, 0)
    time.sleep(sec)
    u.keybd_event(vk, 0, 2, 0)
    time.sleep(0.1)


def tap(h, x, y, wait=1.2, hold=0.15):
    left, top, W, H = rect(h)
    sx, sy = W / 2576.0, H / 1408.0
    activate(h)
    time.sleep(0.05)
    u.SetCursorPos(left + int(x * sx), top + int(y * sy))
    time.sleep(0.08)
    u.mouse_event(2, 0, 0, 0, 0)
    time.sleep(hold)
    u.mouse_event(4, 0, 0, 0, 0)
    time.sleep(wait)


def redbar(im):
    """Red caption ticker bar at the bottom of the top screen."""
    W, H = im.size
    sx, sy = W / 2576.0, H / 1408.0
    px = im.load()
    n = 0
    for y in range(int(600 * sy), int(680 * sy), 6):
        for x in range(int(750 * sx), int(1700 * sx), 12):
            r, g, b = px[x, y]
            if r > 110 and g < 60 and b < 60:
                n += 1
    return n


def battle_ui(im):
    """(orange HUD count, battle timer white count) on the 2576x1408 layout."""
    W, H = im.size
    sx, sy = W / 2576.0, H / 1408.0
    px = im.load()
    orange = white = 0
    for y in range(int(1085 * sy), int(1196 * sy), 3):
        for x in range(int(1330 * sx), int(1681 * sx), 3):
            r, g, b = px[x, y]
            if r > 200 and 90 < g < 175 and b < 80:
                orange += 1
    for y in range(int(65 * sy), int(130 * sy), 2):
        for x in range(int(1600 * sx), int(1820 * sx), 2):
            r, g, b = px[x, y]
            if r > 190 and g > 190 and b > 190:
                white += 1
    return orange, white


def snap(h, out, name):
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, name)
    capture(h).save(p)
    print('saved', p, flush=True)


def stage_field(h, out):
    """At the Kagome Elem. track entrance: talk to Chicory and start the Robattle.

    Talk targeting is tile-alignment based. Chicory can be talked to when the
    player stands on the tile directly below-left of her and faces up; the
    "A Talk" prompt appears then. If another pupil answers, re-align a step.
    """
    snap(h, out, 'field_00_arrival.png')
    hold(h, 'LLEFT', 0.9)      # in through the school gate
    hold(h, 'LPAD', 2.0)       # walk up the track to the cones (left of Genki's cone)
    time.sleep(0.4)
    snap(h, out, 'field_00b_cones.png')
    # The first talk here is Genki (the boy on the table): 2 pages, then the field.
    key(h, 'A', 150)
    time.sleep(2.4)
    snap(h, out, 'field_00c_genki.png')
    for i in range(2):
        key(h, 'A', 150)
        time.sleep(1.5)
    snap(h, out, 'field_00d_genki_done.png')
    hold(h, 'LDOWN', 0.22)     # align on the lane gap between Genki and Chicory
    hold(h, 'LRIGHT', 0.3)
    hold(h, 'LPAD', 0.07)
    hold(h, 'LLEFT', 0.22)     # step to the tile directly below-left of Chicory
    hold(h, 'LPAD', 0.07)
    time.sleep(0.4)
    snap(h, out, 'field_01_prompt.png')
    key(h, 'A', 150)
    time.sleep(2.4)
    snap(h, out, 'field_02_talk.png')
    for i in range(8):         # 8 pages, then the Robattle choice appears
        key(h, 'A', 150)
        time.sleep(1.5)
        snap(h, out, 'field_%02d_page.png' % (3 + i))
    key(h, 'A', 150)           # Robattle
    time.sleep(2.5)
    snap(h, out, 'field_90_vs.png')
    time.sleep(2.0)
    snap(h, out, 'field_91_check.png')
    key(h, 'B', 150)           # leave Medabot Check -> Robattle menu
    time.sleep(1.5)
    snap(h, out, 'field_92_menu.png')
    tap(h, 1286, 1162, 1.6, 0.3)   # Start Robattle (first tap highlights)
    tap(h, 1286, 1162, 2.5, 0.3)   # confirm -> Loading...
    time.sleep(6)
    snap(h, out, 'field_93_loading.png')


def stage_battle(h, out):
    """Mash through the Robattle and save frames where the ticker bar is up.

    The ticker only shows while a Medabot is destroyed (damage reaction), so the
    loop stops pressing keys as soon as the battle HUD or timer disappears and
    records the burst of frames until the HUD returns.
    """
    os.makedirs(out, exist_ok=True)
    for _ in range(120):
        o, tw = battle_ui(capture(h))
        if tw >= 150:
            break
        time.sleep(0.3)
    print('battle timer present', tw, flush=True)
    saved = 0
    for i in range(600):
        for k in ('X', 'Y', 'A') + (('B',) if i % 2 == 0 else ()):
            key(h, k, 60, 0.03)
        dv = DIRS[i % 4]
        u.keybd_event(VK[dv], 0, 0, 0)
        time.sleep(0.28)
        u.keybd_event(VK[dv], 0, 2, 0)
        time.sleep(0.05)
        im = capture(h)
        o, tw = battle_ui(im)
        if tw >= 150 and o < 250:
            print(i, 'orange', o, 'timer', tw, flush=True)
            continue
        # quiet period: burst-capture until the HUD returns
        t1 = time.time()
        last = 0.0
        n = 0
        resumed = False
        while time.time() - t1 < 30:
            im = capture(h)
            o, tw = battle_ui(im)
            el = time.time() - t1
            if el - last >= 0.2:
                rb = redbar(im)
                if rb >= 40:
                    im.save(os.path.join(out, 'bar_%03d.png' % saved))
                    saved += 1
                    print('bar frame', saved, 'rb', rb, 't', round(el, 2), flush=True)
                last = el
                n += 1
            if el > 1.5 and tw >= 150 and o < 250:
                resumed = True
                break
            time.sleep(0.05)
        if not resumed:
            print('battle over; frames saved:', saved, flush=True)
            break
    print('DONE frames saved:', saved, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--exe')
    ap.add_argument('--rom')
    ap.add_argument('--attach', action='store_true', help='use a running Azahar window')
    ap.add_argument('--out', default='pool349_capture')
    ap.add_argument('--stage', choices=['field', 'battle', 'snap'], default='field')
    a = ap.parse_args()
    h = find_window(None, None) if a.attach else find_window(a.exe, a.rom)
    print('window', h, 'rect', rect(h), flush=True)
    if a.stage == 'snap':
        snap(h, a.out, 'snap.png')
    elif a.stage == 'field':
        stage_field(h, a.out)
    elif a.stage == 'battle':
        stage_battle(h, a.out)


if __name__ == '__main__':
    main()
