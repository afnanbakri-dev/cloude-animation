@echo off
REM Render EP5 animasi penuh di PC (Blender 5.3 Eevee) + gabung video akhir. Jalankan dari folder ini (lowpoly).
set GLB=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\3D MODEL GLB
set WORK=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\EP5 Blender
set OUT=%WORK%\frames
"C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b -P ep5anim.py -- --glb "%GLB%" --timing timing.json --render "%OUT%" --res 1.0 --samples 32
ffmpeg -y -framerate 24 -i "%OUT%\%%04d.png" -c:v libx264 -crf 16 -pix_fmt yuv420p "%WORK%\ep5_bg.mp4"
cd final
call compose_pc.bat "%WORK%\ep5_bg.mp4" "F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\EP5 Cuti Sekolah KKM (draf 1).mp4"
