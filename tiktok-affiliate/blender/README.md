# Animasi Blender (cerita & prop)

Skrip Python yang bina semula semua aset 3D toon. Perlu Blender 5.x (atau modul `bpy` dari PyPI pada Python 3.11) dan Pillow.

| Fail | Guna |
|---|---|
| `label.py` | Lukis semula label ClearLab jadi `label.png` (jalankan dulu) |
| `bottle3d.py` | Botol ClearLab toon: `still` (PNG depan/tiga suku), `anim` (pusing 2s), `blend` (simpan .blend) |
| `story3d.py` | Cerita seram "Jangan Garu Jam 2:47": bilik, Aina, Sofea, Si Gatal, 8 shot (1286 frame, 30fps; masa babak ikut suara) |
| `sfx_horror.py` | Jana kesan bunyi seram ke `../sfx/` |

```bash
python label.py
blender -b -P story3d.py -- out/ 720 1280 all 2      # atau: python story3d.py out/ 720 1280 all 2 (modul bpy)
# gabung frame (render setiap 2 frame = gaya "on twos"):
ffmpeg -framerate 15 -pattern_type glob -i 'out/f_*.png' -vf "scale=1080:1920:flags=lanczos,fps=30" -c:v libx264 -crf 16 -pix_fmt yuv420p ../clips/clearlab-sulfur-lotion-cerita.mp4
npm run render -- StoryHorror clearlab-sulfur-lotion
```

Masa shot dalam `story3d.py` (`SHOTS`) mesti sama dengan `SHOT` dalam `templates/StoryHorror.tsx`.
