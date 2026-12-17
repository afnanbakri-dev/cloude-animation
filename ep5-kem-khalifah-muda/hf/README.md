# EP5 overlay (HyperFrames)

Kad bergerak, kapsyen karaoke dan audio atas video Blender.

1. `python tools/build.py` → `index.html` (baca `../lowpoly/timing.json`; reka bentuk dalam `tools/index.src.html`)
2. Audio: `../lowpoly/compose.py` buat `../lowpoly/final/mix.m4a` (VO + SFX + muzik), salin ke `mix.m4a` di sini
3. Letak video Blender sebagai `ep5_bg.mp4` di folder ini
4. `npx hyperframes@0.9.107 render -o "<output>.mp4" --quality delivery`

Semak tanpa video sebenar: `npx hyperframes@0.9.107 snapshot --at 3,20,40`.
