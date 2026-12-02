"""PDFSandbox brand helpers for Instagram renders. Import with: sys.path.insert(0, 'tools'); from brand import logo, ORANGE, CREAM, INK

logo(draw, x, y, scale, bg) picks icon/text colors from the slide background so the icon never disappears:
- light backgrounds (cream/white): orange document, white lines, ink wordmark
- orange background: white document, orange lines, white wordmark (inverted)
- dark backgrounds (ink): orange document, white lines, white wordmark
"""
from PIL import ImageFont

ORANGE = (232, 116, 12); ORANGE_LIGHT = (255, 200, 140); CREAM = (255, 248, 238); INK = (30, 27, 24); WHITE = (255, 255, 255)
FONT = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"

def _lum(c): return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
def _close(a, b, tol=60): return sum(abs(i - j) for i, j in zip(a, b)) < tol

def logo_colors(bg):
    bg = tuple(bg[:3])
    if _close(bg, ORANGE):                      # orange slide: inverted icon
        return dict(doc=WHITE, fold=(255, 220, 185), lines=ORANGE, text=WHITE)
    if _lum(bg) < 110:                          # dark slide
        return dict(doc=ORANGE, fold=ORANGE_LIGHT, lines=WHITE, text=WHITE)
    return dict(doc=ORANGE, fold=ORANGE_LIGHT, lines=WHITE, text=INK)  # light slide

def logo(d, x, y, s=1.0, bg=CREAM):
    c = logo_colors(bg)
    d.rounded_rectangle([x, y, x + 44 * s, y + 54 * s], 8 * s, fill=c["doc"])
    d.polygon([(x + 30 * s, y), (x + 44 * s, y), (x + 44 * s, y + 14 * s)], fill=c["fold"])
    for i in range(3):
        d.rounded_rectangle([x + 10 * s, y + (18 + i * 10) * s, x + 34 * s, y + (22 + i * 10) * s], 2, fill=c["lines"])
    d.text((x + 58 * s, y + 8 * s), "PDFSandbox", font=ImageFont.truetype(FONT, int(30 * s)), fill=c["text"])
