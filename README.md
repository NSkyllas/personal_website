# Nomikos Skyllas portfolio

A static GitHub Pages site. Open `index.html` to preview locally. All local links
are relative, so the same files work from a project subdirectory on GitHub Pages.

The homepage and project index share summaries and figure captions. Keep them
in sync with the corresponding case studies when editing. The two research
figures use values from the studies cited in their captions. The Kalymnos visual
is a schematic and contains no inventory locations or cadastral data.

Figures have phone versions (`assets/images/*-phone.webp`) that pages serve
below 620px. Redraw them with `python tools/phone_figs.py` after changing a
figure's data or style (needs matplotlib). `tools/` is kept out of the
published site through `.gitattributes`.

After editing `assets/css/style.css`, update the `?v=` tag on every page's
stylesheet link to the first 8 characters of `sha1sum assets/css/style.css`,
so browsers fetch the new CSS instead of a cached copy.

## Structured data for search engines and AI tools

Every page has a schema.org JSON-LD block in its head, between
`<!-- jsonld:start -->` and `<!-- jsonld:end -->`. Do not edit those blocks by
hand: the person, publications, thesis, dataset and notebooks are typed in once
in `tools/structured_data.py`, which writes them into all pages
(`python3 tools/structured_data.py`). Run it after changing a publication, an
affiliation, a profile link or a page title. A new page needs a line in its
`PAGES` table.

`publications.bib` (linked from the CV) and the Publications section of
`llms.txt` are also written by that script, with one approved sentence per
paper on what it found. `llms.txt` is a short guide to the site for AI systems, `sitemap.xml` lists the
pages for search engines and `robots.txt` points to the sitemap. Update them
when you add a page or publication, and update `lastmod` in the sitemap.

## CV

Edit the CV in `cv.html` and `nl/cv.html`. After any CV change, regenerate the
downloadable versions with `tools/print_cv.sh` (needs Chrome, Chromium or
chrome-headless-shell; set `CHROME=` if it is not on the PATH). It prints
`cv.html` to `assets/documents/cv.pdf` and `nl/cv.html` to
`assets/documents/cv-nl.pdf` (`tools/print_cv.sh en` or `nl` prints one) on
A4 using the stylesheet's print layout, and rewrites the CV's site links to https://nskyllas.nl/ so the
PDF does not contain local `file://` links. Do not print the CV from a local
copy in a browser: its links would point to files on your machine.

## Dutch version

The homepage, projects overview, CV and contact page have Dutch versions in
`nl/` (https://nskyllas.nl/nl/). The five project case studies are English
only; the Dutch pages say so and link to them. Each page pair is linked with
`hreflang` alternates in the head and an EN | NL switch at the end of the
navigation (`a.lang`); the English case studies' NL switch goes to
`nl/projects.html`. When you change text on one language's page, change the
other one too. The figure images have English labels baked in; only the
hand-drawn annotations and captions are translated. The Dutch headline is
longer, so `html[lang="nl"] .giant` has its own font size.

## Publishing

This repository is the source. It does not serve the live site.
https://nskyllas.nl is served by GitHub Pages from a separate
repository, `NSkyllas/NSkyllas.github.io`, which holds a plain copy of this
one. Pushing here alone does not change the live site.

The custom domain is set by the `CNAME` file (`nskyllas.nl`). Keep it in this
repository: publishing copies files with `rsync --delete`, so a `CNAME` that
exists only in the Pages repository would be deleted and the domain switched
off. The old address, https://nskyllas.github.io, redirects to the domain.
DNS is managed at mijn.host: four A and four AAAA records for GitHub Pages on
the bare domain, `www` as a CNAME to `nskyllas.github.io.`, and a
`_github-pages-challenge-NSkyllas` TXT record that verifies the domain on
GitHub. Leave the MX, SPF and DMARC records alone.

To publish, commit and push here first, then copy the files across:

```sh
git clone git@github.com:NSkyllas/NSkyllas.github.io.git ../pages  # once
git -C ../pages pull --ff-only
rm -rf /tmp/site && mkdir /tmp/site && git archive HEAD | tar -x -C /tmp/site
rsync -a --delete --exclude=.git /tmp/site/ ../pages/
cd ../pages && git add -A && git commit -m "<same message>

From NSkyllas/personal_website main." && git push
```

`git archive` leaves out `tools/` and `.gitattributes` (marked
`export-ignore`). The live site updates about a minute after the push. To
confirm, check that the `style.css?v=` tag in the live page source matches
this repository.
