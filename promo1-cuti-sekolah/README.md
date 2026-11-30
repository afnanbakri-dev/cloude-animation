# Promo 1: Cuti Sekolah (Perkampungan Al-Hijrah)

HyperFrames 1080x1920. Storyboard: /mnt/project-files/storyboard/storyboard-promo-cuti-sekolah.html

1. `python3 tools/gen_vo.py` (perlu env `ELEVENLABS_API_KEY`; `--estimate` untuk pratonton tanpa suara)
2. `python3 tools/plan.py` -> timing.json
3. `python3 tools/build.py` -> index.html
4. `npx hyperframes render -o promo1.mp4`
