from PIL import Image, ImageDraw, ImageFont

W, H = 2400, 1000
img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
# horizontal gradient: cream centre -> golden edges (flat-ish bands for toon feel)
c0, c1 = (255, 246, 214), (245, 200, 22)
for x in range(W):
    t = min(1, abs(x - W / 2) / (W * 0.30)) ** 1.6
    col = tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3))
    d.line([(x, 0), (x, H)], fill=col)
I = "/usr/share/fonts/opentype/inter/"
BRN, BRN2, GOLD = (92, 58, 14), (140, 100, 40), (226, 168, 40)
cx = W // 2
# logo box
f_logo = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 54)
d.rounded_rectangle([cx - 160, 60, cx + 160, 140], radius=10, outline=GOLD, width=5, fill=(255, 250, 230))
d.text((cx, 100), "ClearLab", font=f_logo, fill=BRN2, anchor="mm")
f_big = ImageFont.truetype(I + "Inter-ExtraBold.otf", 86)
d.text((cx, 215), "SULFUR ANTI-ITCH", font=f_big, fill=BRN, anchor="mm")
d.text((cx, 315), "MOISTURIZING LOTION", font=f_big, fill=BRN, anchor="mm")
f_sm = ImageFont.truetype(I + "Inter-SemiBold.otf", 34)
d.text((cx, 385), "Anti-itch · Moisturizes and nourishes", font=f_sm, fill=BRN2, anchor="mm")
# gold drop
dx, dy = cx, 600
d.polygon([(dx, dy - 170), (dx - 105, dy + 10), (dx + 105, dy + 10)], fill=GOLD)
d.ellipse([dx - 110, dy - 80, dx + 110, dy + 130], fill=GOLD)
d.ellipse([dx - 80, dy - 50, dx + 80, dy + 105], fill=(246, 206, 92))
d.ellipse([dx - 52, dy - 30, dx - 20, dy + 40], fill=(255, 244, 205))
for bx, by, r in [(dx + 130, dy - 40, 26), (dx + 150, dy + 60, 18), (dx - 140, dy + 90, 20)]:
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=(236, 178, 50))
# round badge
d.ellipse([cx - 420, 470, cx - 300, 590], outline=(150, 140, 110), width=6)
d.text((cx - 360, 530), "✓", font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 60), fill=(150, 140, 110), anchor="mm")
f_xs = ImageFont.truetype(I + "Inter-Medium.otf", 30)
d.text((cx, 800), "Sulfur · Sophora Flavescens Root Extract", font=f_xs, fill=BRN2, anchor="mm")
d.text((cx, 845), "Moisturizes and calms itchy skin", font=f_xs, fill=BRN2, anchor="mm")
d.rounded_rectangle([cx - 150, 890, cx + 10, 940], radius=25, fill=(40, 30, 20))
d.rounded_rectangle([cx + 20, 890, cx + 130, 940], radius=25, outline=BRN, width=4)
import os
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "label.png"))
print("ok")
