# -*- coding: utf-8 -*-
"""쇼룸 공유 이미지(og.png)와 앱 아이콘 생성."""
from PIL import Image, ImageDraw, ImageFont

SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.otf"
SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

CREAM = (251, 243, 232)
PLUM = (59, 33, 54)
GOLD = (177, 138, 72)
ROSE = (244, 217, 223)
LAV = (228, 221, 244)
MINT = (217, 236, 226)


def radial(base, color, cx, cy, r, alpha=140):
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    steps = 26
    for i in range(steps, 0, -1):
        rr = int(r * i / steps)
        a = int(alpha * (1 - i / steps) ** 1.5 / 3)
        d.ellipse([cx - rr, cy - rr * 0.62, cx + rr, cy + rr * 0.62], fill=color + (a,))
    return Image.alpha_composite(base.convert("RGBA"), layer)


def make_og(path="og.png"):
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), CREAM)
    img = radial(img, ROSE, 130, 40, 620, 210)
    img = radial(img, LAV, 1090, 90, 560, 200)
    img = radial(img, MINT, 640, 660, 700, 170)
    d = ImageDraw.Draw(img)

    # frame
    d.rounded_rectangle([40, 34, W - 40, H - 34], radius=22, outline=(227, 207, 168), width=2)
    d.rounded_rectangle([50, 44, W - 50, H - 44], radius=17, outline=(240, 228, 206), width=1)

    # moon
    d.arc([930, -40, 1210, 240], start=120, end=300, fill=(208, 180, 128), width=3)

    f_over = ImageFont.truetype(SANS, 20)
    f_title = ImageFont.truetype(SERIF, 74)
    f_sub = ImageFont.truetype(SANS, 26)
    f_stat = ImageFont.truetype(SANS, 30)
    f_small = ImageFont.truetype(SANS, 19)

    d.text((96, 92), "A T E L I E R   D A L B I T   ·   S H O W R O O M", font=f_over, fill=GOLD)
    d.text((92, 140), "단단콩", font=f_title, fill=PLUM)
    d.text((92, 232), "디지털 템플릿 쇼룸", font=f_title, fill=PLUM)
    d.text((96, 348), "직접 만든 플래너 · 템플릿 · 전자책 22종", font=f_sub, fill=(104, 74, 95))
    d.text((96, 388), "스마트스토어 · 크몽 · 래피드에서 바로 구매", font=f_sub, fill=(104, 74, 95))

    # price pill
    d.rounded_rectangle([96, 452, 470, 520], radius=34, fill=PLUM)
    d.text((128, 463), "오픈특가 4,900원부터", font=f_stat, fill=CREAM)

    d.text((96, 556), "dandankong95.github.io/dandan-showroom", font=f_small, fill=(151, 121, 141))

    # card stack on the right
    d.rounded_rectangle([700, 330, 1110, 520], radius=20, fill=(255, 253, 248), outline=(227, 207, 168), width=2)
    d.text((734, 358), "2027 가계부 · 플래너 7종", font=ImageFont.truetype(SERIF, 30), fill=PLUM)
    d.text((734, 402), "7장 PDF · 인쇄 · 굿노트 겸용", font=ImageFont.truetype(SANS, 21), fill=(104, 74, 95))
    for i, col in enumerate([ROSE, LAV, MINT]):
        x = 734 + i * 108
        d.rounded_rectangle([x, 442, x + 92, 500], radius=10, fill=col)
    img.save(path)
    print("saved", path, img.size)


def make_icon(path="apple-touch-icon.png", size=180):
    img = Image.new("RGB", (size, size), PLUM)
    d = ImageDraw.Draw(img)
    pad = int(size * 0.28)
    d.ellipse([pad, pad, size - pad, size - pad], fill=(231, 207, 165))
    d.ellipse([pad + int(size * 0.13), pad - int(size * 0.05), size + int(size * 0.12), size - pad - int(size * 0.05)], fill=PLUM)
    img.save(path)
    print("saved", path, img.size)


if __name__ == "__main__":
    make_og()
    make_icon()
