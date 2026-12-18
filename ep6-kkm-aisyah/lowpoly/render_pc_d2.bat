@echo off
REM Promo KKM 2 draf 2: render semula babak kenduri (s03, s12) sahaja, frame lain salin dari frames_d1.
REM Jalankan dari folder ini (lowpoly) dalam PowerShell. Perlu: Blender 5.3, ffmpeg, Node (npx).
set GLB=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\3D MODEL GLB
set WORK=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\KKM2 Blender
set OUT=%WORK%\frames_d2
set FINAL=F:\PERKAMPUNGAN AL HIJRAH\CONTENT ANIMATION\Promo KKM 2 Aisyah Tak Berani (draf 2).mp4
set BL="C:\Program Files\Blender Foundation\Blender 5.3\blender.exe"
%BL% -b -P ep6anim.py -- --glb "%GLB%" --timing timing.json --render "%OUT%" --res 1.0 --samples 32 --frames 306-426
%BL% -b -P ep6anim.py -- --glb "%GLB%" --timing timing.json --render "%OUT%" --res 1.0 --samples 32 --frames 1222-1348
robocopy "%WORK%\frames_d1" "%OUT%" *.png /XC /XN /XO /NFL /NDL /NJH /NJS
ffmpeg -y -framerate 24 -i "%OUT%\%%04d.png" -c:v libx264 -crf 14 -pix_fmt yuv420p "..\hf\kkm2_bg.mp4"
cd ..\hf
call npx --yes hyperframes@0.9.107 render -o "%FINAL%" --quality delivery
