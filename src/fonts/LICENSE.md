# Unscii

`unscii-16.woff2` is made from Viznut's `unscii-16.ttf`: https://viznut.fi/unscii/

Unscii is in the public domain, except for the `unscii-16-full` variant, which is GPL because it includes glyphs from GNU Unifont. This theme uses `unscii-16`, not `unscii-16-full`.

I changed two things: curly quotes are drawn as straight ones, and the baseline sits under the letters instead of at the bottom of the cell. It's the same file my Hugo theme uses, and the script that makes it is there: [`scripts/build-font.py`](https://github.com/chandlertee/hugo-theme-1bit/blob/main/scripts/build-font.py).
