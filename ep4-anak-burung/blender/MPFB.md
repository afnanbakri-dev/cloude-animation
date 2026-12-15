# Watak MPFB untuk EP4

`stills.py --real --mpfb` membina Amir dan Daus dengan MPFB (MakeHuman Plugin For Blender).

Keperluan (sekali sahaja):
1. Pasang extension MPFB (dari extensions.blender.org, atau zip `src/mpfb` dari github.com/makehumancommunity/mpfb2).
2. Unzip asset pack CC0 ke folder data MPFB (`.../extensions/.user/user_default/mpfb/data`):
   makehuman_system_assets, hair01, eyebrows01, eyelashes01, shoes01, suits01, hats01, skins01, faceunits01.

Contoh render still: `blender -b -P blender/stills.py -- --real --mpfb --engine CYCLES --samples 48 --res 0.5 --render out/`
