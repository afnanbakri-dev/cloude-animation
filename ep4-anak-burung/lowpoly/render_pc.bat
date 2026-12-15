@echo off
REM Render EP4 animasi penuh di PC (Blender 5.3 Eevee). Jalankan dari folder ini.
set GLB=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\3D MODEL GLB
set OUT=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\EP4 Blender\frames
blender -b -P ep4anim.py -- --glb "%GLB%" --timing timing.json --render "%OUT%" --res 1.0 --samples 32
ffmpeg -y -framerate 24 -i "%OUT%\%%04d.png" -c:v libx264 -crf 16 -pix_fmt yuv420p "F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\EP4 Blender\ep4_bg.mp4"
