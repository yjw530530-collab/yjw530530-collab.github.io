from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1200, 630
BG = (8, 28, 23)
GREEN = (62, 214, 155)
WHITE = (240, 248, 244)
MUTED = (150, 175, 165)
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

def bold(size):
    return ImageFont.truetype(FONT, size)
def text(d, xy, s, size, fill, bold_w=0, anchor="la"):
    f = bold(size)
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=bold_w, stroke_fill=fill)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img, "RGBA")

# background decoration
d.ellipse((640, -260, 1500, 420), fill=(13, 66, 51, 255))
d.ellipse((760, -80, 1320, 480), fill=(22, 86, 68, 255))
d.ellipse((-120, 470, 520, 820), fill=(14, 52, 42, 255))

# badge
d.rounded_rectangle((60, 46, 470, 92), 23, outline=(46, 150, 112, 255), width=2, fill=(16, 60, 47, 255))
text(d, (82, 69), "ALL-IN-ONE STUDIO · 통합 링크허브", 21, GREEN, 0, anchor="lm")

# title
text(d, (60, 124), "올인원 스튜디오", 46, WHITE, 1)
text(d, (60, 182), "양재욱", 78, GREEN, 1)
text(d, (60, 300), "인테리어·집수리 · 전자책", 38, WHITE, 1)
text(d, (60, 352), "디지털 템플릿 · 생활꿀템", 38, WHITE, 1)

# pills
pills = ["01 상담·견적", "02 전자책", "03 템플릿·스티커", "04 계산기·꿀템"]
x = 60
for p in pills:
    tw = d.textlength(p, font=bold(20))
    d.rounded_rectangle((x, 430, x + tw + 34, 472), 21, fill=(18, 52, 43, 255), outline=(56, 128, 108, 255), width=1)
    text(d, (x + 17, 451), p, 20, (214, 236, 225), 0, anchor="lm")
    x += tw + 46

text(d, (60, 522), "무료 계산기 3종 · 크몽 · 유페이퍼 · MDMarket · Gumroad", 22, MUTED)
text(d, (60, 566), "yjw530530-collab.github.io/hub.html", 22, (170, 215, 198), 0)

# right panel
panel = (708, 92, 1140, 540)
d.rounded_rectangle(panel, 26, fill=(18, 56, 46, 235), outline=(60, 140, 114, 255), width=2)
text(d, (736, 128), "모두 한 번에 연결", 24, GREEN, 0)
rows = [
    ("01", "집수리·인테리어 상담", "크몽 · 당근"),
    ("02", "전자책 · 실전 매뉴얼", "유페이퍼"),
    ("03", "템플릿 · 오디오 · 스티커", "MDMarket · Gumroad"),
    ("04", "무료 계산기 · 생활꿀템", "웹툴 · 유튜브 · 인스타"),
]
y = 176
for n, t, s in rows:
    d.rounded_rectangle((736, y, 790, y + 46), 14, fill=(30, 98, 78, 255))
    text(d, (763, y + 23), n, 22, GREEN, 1, anchor="mm")
    text(d, (806, y + 6), t, 25, WHITE, 1)
    text(d, (806, y + 38), s, 18, MUTED)
    y += 86

out = "work/webtool-site/hub-og.png"
img.save(out, optimize=True)
print("saved", out)
