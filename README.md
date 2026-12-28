# Unicorn Facet

![Unicorn Facet in Regular and Medium, showing the faceted curves of Agé, an ampersand, and the figures 2 and 3](images/specimen.svg)

Unicorn Facet is a flared sans serif designed by George Hastings for [Unicorn Studio](https://www.unicorn.studio/). It pairs the plain structure of a grotesque with the cut-stone feel of inscriptional lettering.

Every curve is a series of short, straight lines. At text sizes they blend into a crisp edge. Set the type large and you can count the sides of the **O**.

## Get the fonts

Use **Code → Download ZIP** on GitHub for the whole family, or pick a file below.

| Weight | Desktop | Web |
| --- | --- | --- |
| Regular · 400 | [TTF](fonts/ttf/UnicornFacet-Regular.ttf) · [OTF](fonts/otf/UnicornFacet-Regular.otf) | [WOFF2](fonts/woff2/UnicornFacet-Regular.woff2) · [WOFF](fonts/woff/UnicornFacet-Regular.woff) |
| Medium · 500 | [TTF](fonts/ttf/UnicornFacet-Medium.ttf) · [OTF](fonts/otf/UnicornFacet-Medium.otf) | [WOFF2](fonts/woff2/UnicornFacet-Medium.woff2) · [WOFF](fonts/woff/UnicornFacet-Medium.woff) |

**For desktop use**, double-click both TTF files and choose Install. The OTF files carry the same design and kerning. Install just one format per weight to avoid duplicate entries. Look for `UnicornFacet` in your font menu.

**For the web**, use WOFF2. Copy the [stylesheet](fonts/unicorn-facet.css) and the `woff2` and `woff` folders into your site's `fonts/` directory. The stylesheet uses WOFF as a fallback.

```html
<link rel="stylesheet" href="/fonts/unicorn-facet.css">
```

```css
body {
  font-family: "Unicorn Facet", sans-serif;
  font-weight: 400;
}

h1, h2 {
  font-weight: 500;
}
```

## Design

The strokes stay close in weight and flare gently at the ends. Look at the arm of the **a** and the lower stroke of the **e** for two places where the stroke tapers instead. The **t** has a straight-cut join.

Wide, open forms give the letters room in short passages of text. The angles and flares are most visible in headlines, wordmarks, and packaging.

## Character set

Both weights cover all 319 encoded characters in [Google Fonts Latin Core](https://github.com/googlefonts/glyphsets/blob/main/data/results/nam/GF_Latin_Core.nam). Each maps 357 Unicode code points to 356 distinct glyphs. The regular space and nonbreaking space share a glyph.

- **Latin** includes all 95 printable Basic Latin characters, 85 of 96 Latin-1 Supplement characters, and 111 of 128 Latin Extended-A characters. Other letters include Ș ș Ț ț ẞ Ẽ ẽ Ẁ Ẃ Ẅ Ỳ.
- **Punctuation and symbols** include – — ‘ ’ ‚ “ ” „ • … ‹ › « » ¡ ¿ § ¶ © ® ™ ° · × ÷ −
- **Currency** includes $ ¢ £ ¥ €
- **Accents** include 14 combining marks and the spacing forms ˆ ˇ ˘ ˙ ˚ ˛ ˜ ˝

Supported languages include Catalan, Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Hungarian, Icelandic, Italian, Latvian, Lithuanian, Maltese, Norwegian, Polish, Portuguese, Romanian, Slovak, Slovenian, Spanish, Swedish, Turkish, and Welsh.

**OpenType** support is limited to kerning. Figures are proportional. There are no fi/fl ligatures, tabular figures, small caps, or stylistic alternates.

<details>
<summary>Coverage limits</summary>

- Missing symbols include ± µ ¬ ¤ ¹ ² ³ ¼ ½ ¾.
- Missing letters include Ĉ ĉ Ĝ ĝ Ĥ ĥ Ĵ ĵ Ŋ ŋ Ŧ ŧ ĸ ŉ ſ Ĳ ĳ Ə ə.
- Vietnamese coverage is incomplete. Greek and Cyrillic are unsupported.

</details>

## Rebuild the fonts

The original [TrueType files](fonts/ttf/) are the inputs for [build.py](build.py). To regenerate the CFF-based OTFs and both web formats, run these commands from the repository root in a Python virtual environment.

```sh
python -m pip install "fonttools[woff]==4.65.0"
python build.py
```

## License

Copyright © 2026 Unicorn Studio. Unicorn Facet is available under the [MIT License](LICENSE). Personal and commercial use are welcome. Include the copyright and license notice when redistributing the fonts.
