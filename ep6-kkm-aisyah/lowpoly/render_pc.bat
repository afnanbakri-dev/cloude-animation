@echo off
REM Promo KKM 2 "Aisyah Tak Berani?": Blender (Eevee) -> kkm2_bg.mp4 -> HyperFrames (kad + kapsyen + audio mix.m4a) -> MP4 akhir.
REM Jalankan dari folder ini (lowpoly). Perlu: Blender 5.3, ffmpeg, Node (npx).
set GLB=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\3D MODEL GLB
set WORK=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\KKM2 Blender
set OUT=%WORK%\frames_d1
set FINAL=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\Promo KKM 2 Aisyah Tak Berani (draf 1).mp4
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P ep6anim.py -- --glb "%GLB%" --timing timing.json --render "%OUT%" --res 1.0 --samples 32
ffmpeg -y -framerate 24 -i "%OUT%\%%04d.png" -c:v libx264 -crf 14 -pix_fmt yuv420p "..\hf\kkm2_bg.mp4"
cd ..\hf
call npx --yes hyperframes@0.9.107 render -o "%FINAL%" --quality delivery
