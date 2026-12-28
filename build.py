"""Rebuild the OTF, WOFF2 and WOFF files from the original static TTFs."""

from pathlib import Path

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.ttLib import TTFont


FONTS = Path(__file__).parent / "fonts"


def make_otf(font, weight):
    """Convert the straight-sided TrueType contours to CFF winding and format."""
    glyphs = font.getGlyphSet()
    charstrings = {}
    for name in font.getGlyphOrder():
        pen = T2CharStringPen(glyphs[name].width, glyphs)
        glyphs[name].draw(ReverseContourPen(pen))
        charstrings[name] = pen.getCharString(optimize=False)

    for tag in ("glyf", "loca", "prep", "cvt ", "fpgm", "gasp"):
        if tag in font:
            del font[tag]
    font["post"].formatType = 3.0
    font["head"].flags &= ~2  # Bit 1 is specific to TrueType outlines.
    builder = FontBuilder(font=font)
    builder.setupMaxp()
    names = font["name"]
    builder.setupCFF(
        names.getDebugName(6),
        {
            "FullName": names.getDebugName(4),
            "FamilyName": names.getBestFamilyName(),
            "Weight": weight,
            "version": names.getDebugName(5).removeprefix("Version "),
        },
        charstrings,
        {},
    )


def build():
    for weight in ("Regular", "Medium"):
        stem = f"UnicornFacet-{weight}"
        source = FONTS / "ttf" / f"{stem}.ttf"
        for fmt in ("otf", "woff2", "woff"):
            target = FONTS / fmt / f"{stem}.{fmt}"
            target.parent.mkdir(exist_ok=True)
            with TTFont(source, recalcTimestamp=False) as font:
                if fmt == "otf":
                    make_otf(font, weight)
                else:
                    font.flavor = fmt
                font.save(target)


if __name__ == "__main__":
    build()
