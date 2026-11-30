# Borak Hadis Ep 1: Seekor Lembu, Sebuah Tawaran

HyperFrames project (1080x1920, ~73s). Hadis: Sahih al-Bukhari 1339, Sahih Muslim 2372.

- `tools/lines.json` – skrip dialog (*kata kunci* jadi oren dalam caption)
- `tools/gen_vo.py` – jana suara ElevenLabs + timestamp (`~/.el_key` atau `ELEVEN_KEY_FILE`; jangan commit key)
- `tools/plan.py` – kira masa babak & caption → `timing.json`
- `tools/build.py` – masukkan `timing.json` ke `tools/index.src.html` → `index.html`
- Render: `npx hyperframes render -o ep1.mp4`

Laluan fail dalam skrip tools menggunakan direktori kerja asal (~/vo, ~/hf); ubah ikut keperluan.
