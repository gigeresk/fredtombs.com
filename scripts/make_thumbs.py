# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Make the square post images in images/thumbs/.

    uv run scripts/make_thumbs.py

Each is 480x480: a 100px thumbnail on the front page at any pixel density, and
big enough for a link-preview card. A post points at its image with `image:` in
front matter (or by hand in blog-bugfix.html, which has no markdown source).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "images" / "thumbs"
SIZE = 480

# Post name -> (source image, square crop box). A tight crop reads better than
# a whole die, which turns to noise at 100px.
CROPS = {
    "blog-mocarabe-asic": ("images/mocarabe/tt-gds-render.jpg", (1140, 170, 1440, 470)),
    "blog-mocarabe-fpga": ("images/mocarabe/u280-floorplan.jpg", (10, 210, 550, 750)),
}

# The ABC post has no figures, so draw the assert from lpkCut.c:200 instead.
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"
BG = "#161514"
INK = "#e3e0d9"
FN = "#e3c78a"
FAIL = "#e8716b"


def crop(name, source, box):
    image = Image.open(ROOT / source).convert("RGB").crop(box)
    image.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / f"{name}.jpg", quality=85, optimize=True)


def assert_card():
    image = Image.new("RGB", (SIZE, SIZE), BG)
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype(MONO, 50)
    x = 34
    draw.text((x, 92), "assert", font=font, fill=FN)
    draw.text((x + draw.textlength("assert", font=font), 92), "( ...", font=font, fill=INK)
    draw.text((x, 172), "& 0xffff0000", font=font, fill=INK)
    draw.text((x, 252), ");", font=font, fill=INK)
    draw.text((x, 332), "failed.", font=font, fill=FAIL)
    image.save(OUT / "blog-bugfix.png", optimize=True)


def flopshop_card():
    # flopshop.io's waveform viewer in dark mode, ASCII radix, showing a
    # module that steps through "FLOPSHOP" one letter per clock. Captured at
    # 3x in a narrow window; centred on the viewer's background to square it.
    strip = Image.open(ROOT / "images/flopshop/waveform-flopshop.png").convert("RGB")
    side = strip.width
    image = Image.new("RGB", (side, side), (30, 30, 30))
    image.paste(strip, (0, (side - strip.height) // 2))
    image.resize((SIZE, SIZE), Image.LANCZOS).save(OUT / "blog-flopshop.jpg", quality=85, optimize=True)


def main():
    OUT.mkdir(exist_ok=True)
    for name, (source, box) in CROPS.items():
        crop(name, source, box)
    assert_card()
    flopshop_card()


if __name__ == "__main__":
    main()
