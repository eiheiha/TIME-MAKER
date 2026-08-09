from PIL import Image, ImageDraw
import math

PEACH = (247, 183, 140)
PEACH_D = (210, 130, 84)
CREAM = (253, 247, 241)
INK = (92, 70, 58)
YEL = (242, 193, 78)
PINK = (244, 170, 170)


def make_icon(size, maskable):
    S = size
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    r = 0 if maskable else int(S * 0.22)
    if r == 0:
        d.rectangle([0, 0, S, S], fill=PEACH)
    else:
        d.rounded_rectangle([0, 0, S, S], radius=r, fill=PEACH)
        d.rounded_rectangle(
            [int(S * 0.035), int(S * 0.035), S - int(S * 0.035), S - int(S * 0.035)],
            radius=r - int(S * 0.035),
            outline=CREAM,
            width=int(S * 0.02),
        )

    cx, cy = S // 2, int(S * 0.57)
    R = int(S * 0.30)

    # 铅笔耳（画在表盘下方，作为品牌耳朵）
    ph = int(S * 0.34)
    pw = int(S * 0.085)
    pencil = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pencil)
    tip_h = int(ph * 0.22)
    pd.polygon([(0, ph), (pw, ph), (pw / 2, ph - tip_h)], fill=PEACH_D)
    pd.rectangle([0, 0, pw, ph - tip_h], fill=YEL)
    pd.rectangle([0, 0, pw, int(ph * 0.16)], fill=PINK)

    pl = pencil.rotate(25, expand=True)
    pr = pencil.rotate(-25, expand=True)
    ey = int(cy - R * 0.62) - pr.height // 2
    ex_left = cx - int(S * 0.17) - pl.width // 2
    ex_right = cx + int(S * 0.17) - pr.width // 2
    img.paste(pl, (ex_left, ey), pl)
    img.paste(pr, (ex_right, ey), pr)

    # 表盘 + 指针（叠在铅笔上方）
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=CREAM)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=PEACH_D, width=int(S * 0.012))

    def line(ang, length, w, color):
        rad = math.radians(ang)
        x2 = cx + length * math.sin(rad)
        y2 = cy - length * math.cos(rad)
        d.line([cx, cy, x2, y2], fill=color, width=w, joint="curve")

    line(35, int(R * 0.80), int(S * 0.032), PEACH_D)   # 分针
    line(-58, int(R * 0.54), int(S * 0.040), INK)       # 时针
    d.ellipse(
        [cx - int(S * 0.024), cy - int(S * 0.024), cx + int(S * 0.024), cy + int(S * 0.024)],
        fill=PEACH_D,
    )
    return img


base = make_icon(512, False)
base.save("public/icon-512.png")
base.resize((192, 192), Image.LANCZOS).save("public/icon-192.png")
make_icon(512, True).save("public/icon-maskable-512.png")
print("icons generated: icon-192.png, icon-512.png, icon-maskable-512.png")
