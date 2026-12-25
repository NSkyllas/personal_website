# Nomikos Skyllas portfolio

A static GitHub Pages site. Open `index.html` to preview locally. All local links
are relative, so the same files work from a project subdirectory on GitHub Pages.

The homepage and project index share summaries and figure captions. Keep them
in sync with the corresponding case studies when editing. The two research
figures use values from the studies cited in their captions. The Kalymnos visual
is a schematic and contains no inventory locations or cadastral data.

Edit the CV in `cv.html`. When updating the downloadable version, print the CV
page to PDF with browser headers and footers disabled and save it as
`assets/documents/cv.pdf`. The stylesheet includes a print layout.

Figures have phone versions (`assets/images/*-phone.webp`) that pages serve
below 620px. Redraw them with `python tools/phone_figs.py` after changing a
figure's data or style (needs matplotlib). `tools/` is kept out of the
published site through `.gitattributes`.

After editing `assets/css/style.css`, update the `?v=` tag on every page's
stylesheet link to the first 8 characters of `sha1sum assets/css/style.css`,
so browsers fetch the new CSS instead of a cached copy.
