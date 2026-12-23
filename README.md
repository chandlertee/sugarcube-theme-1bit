# 1-bit: a SugarCube theme

A two-color theme for [SugarCube 2](https://www.motoslave.net/sugarcube/2/) stories in [Twine](https://twinery.org). It restyles everything SugarCube draws by itself, so the whole thing reads as one 1-bit screen. That covers the sidebar, menus, the Saves, Settings, Restart, Jump To and Share dialogs, every form macro, error views, and debug mode.

**[Live demo](https://chandlertee.github.io/sugarcube-theme-1bit/)** · [with text glyphs](https://chandlertee.github.io/sugarcube-theme-1bit/glyphs/) · [debug mode](https://chandlertee.github.io/sugarcube-theme-1bit/?debug)

## Rules it keeps

- **Two colors.** `#222323` and `#f0f6f0`, the [1bit Monitor Glow](https://lospec.com/palette-list/1bit-monitor-glow) palette by Polyducks. No grays, no opacity, no fades.
- **State without color.** SugarCube's built-in theme uses green for "on", red for "delete" and gray for things you can't use. Here:
  - inverted means *on* or *hovered*
  - a dashed line means *deactivated*
  - a thicker line means *focused*, for getting around by keyboard
  - a double border means *destructive*
  - a dither pattern means *partial*: the dialog overlay, and a meter that's running low
- **One pixel grid.** Type is [Unscii-16](https://viznut.fi/unscii/), set at whole multiples of 16px so it stays crisp. Every stroke is one font pixel thick.
- **Emphasis without weights.** Unscii has no bold or italic, so **strong** text is inverted, *emphasis* gets a dotted underline, and highlighted text gets a dithered frame.
- **Light and dark.** It follows the player's system setting by default. Players can override that in Settings. In Windows high contrast mode it takes on the player's own two colors.

It shares its colors, font and rules with my [Hugo theme](https://github.com/chandlertee/hugo-theme-1bit).

## Install (Twine 2)

1. Open your story and go to **Story → Details** to confirm the format is SugarCube 2.37 or later.
2. Copy all of [`dist/1bit.css`](dist/1bit.css) into **Story → Stylesheet**. The font is embedded, so there's nothing else to host.
3. *Optional:* copy [`dist/1bit.js`](dist/1bit.js) into **Story → JavaScript**. It adds a Theme option (Auto / Dark / Light) to the Settings dialog.
4. *Optional:* paste [`dist/glyphs.css`](dist/glyphs.css) **after** `1bit.css`. It replaces SugarCube's icon font with characters drawn in Unscii (`<` `▶` `+` `×` `[✓]`).

Tweego users can drop the `dist/` files into the project folder. Tweego picks up `.css` and `.js` files automatically.

## Customize

Everything hangs off a few custom properties. Override them at the end of your stylesheet:

```css
:root {
  --1bit-dark: #000000;   /* any two colors */
  --1bit-light: #ffffff;
  --1bit-size: 32px;      /* 16px multiples keep the font crisp: 16, 32, 48, 64 */
  --1bit-measure: 56ch;   /* passage line length */
  --1bit-bar-width: 10em; /* sidebar */
}
```

`--1bit-size` sets both the type and the pixel grid. At the default 16px, a 375px-wide phone fits about 40 characters per line. Set it to `32px` for big, chunky text. That's about 16 characters per line on the same phone, so try it there first.

### Icons or glyphs?

The base theme keeps SugarCube's icon font and only recolors it. That's the safer default, because SugarCube owns those icons and updates them. `glyphs.css` is an opt-in that mirrors SugarCube 2.37's icon rules. If a future SugarCube release adds an icon it doesn't know about, that icon falls back to the built-in glyph rather than breaking.

## Develop

`src/` is the source and `dist/` is what you paste. `scripts/build.py` inlines the font into `dist/1bit.css`. Given SugarCube's `format.js`, it also compiles [`demo/demo.twee`](demo/demo.twee) into `docs/`. The demo is a kitchen sink: every passage exercises part of SugarCube's built-in UI.

```bash
python3 scripts/build.py                          # dist/ only
python3 scripts/build.py --demo path/to/format.js # dist/ + docs/ demo
```

No dependencies beyond Python 3. Pushes to `main` rebuild the demo on GitHub Pages using the official SugarCube release.

## Credits

- Theme: MIT © Chandler Thompson. See [LICENSE](LICENSE).
- [1bit Monitor Glow](https://lospec.com/palette-list/1bit-monitor-glow) palette by [Polyducks](https://lospec.com/polyducks), via Lospec.
- [Unscii-16](https://viznut.fi/unscii/) by Viznut: public domain. See [`src/fonts/LICENSE.md`](src/fonts/LICENSE.md).
- [SugarCube](https://github.com/tmedwards/sugarcube-2) by Thomas Michael Edwards: BSD-2-Clause. It's downloaded at build time for the demo, not included here.
