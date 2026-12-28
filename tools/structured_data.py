"""Write the schema.org JSON-LD blocks into the site's pages.

All structured data (the Person, publications, thesis, dataset and notebooks)
is typed in once below and written into each page between the markers
<!-- jsonld:start --> and <!-- jsonld:end -->, just before </head>. A page
without markers gets them added. Run from the repo root after changing a
publication, affiliation or profile link:

    python3 tools/structured_data.py

Values come from cv.html and the project pages; add nothing that the site
itself does not state.
"""
import json
import re
from pathlib import Path

SITE = "https://nskyllas.nl/"
PERSON_ID = SITE + "#person"
START, END = "<!-- jsonld:start -->", "<!-- jsonld:end -->"

PERSON = {
    "@type": "Person",
    "@id": PERSON_ID,
    "name": "Nomikos Skyllas",
    "alternateName": "Νομικός Σκυλλάς",
    "url": SITE,
    "email": "mailto:nomikos.skyllas@gmail.com",
    "jobTitle": "Environmental scientist",
    "description": "Environmental scientist working on ecological modelling, "
                   "climate–ecology interactions, spatial analysis and scientific computing.",
    "address": {"@type": "PostalAddress", "addressLocality": "Utrecht", "addressCountry": "NL"},
    "worksFor": {"@type": "Organization", "name": "Regelink Ecologie & Landschap"},
    "alumniOf": [
        {"@type": "CollegeOrUniversity", "name": "University of Groningen"},
        {"@type": "CollegeOrUniversity", "name": "Utrecht University"},
    ],
    "hasCredential": {
        "@type": "EducationalOccupationalCredential",
        "credentialCategory": "degree",
        "name": "PhD",
        "recognizedBy": {"@type": "CollegeOrUniversity", "name": "University of Groningen"},
    },
    "knowsAbout": [
        "Quantitative ecology", "Ecological modelling", "Climate–ecology interactions",
        "Movement ecology", "Bird migration", "Arctic climate change",
        "Spatial analysis", "GIS", "Least-cost path modelling",
        "Climate model simulations", "ERA5", "Scientific computing", "Python", "R",
    ],
    "identifier": {"@type": "PropertyValue", "propertyID": "ORCID",
                   "value": "0000-0003-2273-2280"},
    "sameAs": [
        "https://orcid.org/0000-0003-2273-2280",
        "https://github.com/NSkyllas",
        "https://nl.linkedin.com/in/nomikos-skyllas",
        "https://www.researchgate.net/profile/Nomikos-Skyllas",
    ],
}

ME = {"@id": PERSON_ID}


def people(*names):
    return [ME if n == "me" else {"@type": "Person", "name": n} for n in names]


def article(key, title, authors, year, journal, volume, issue, number, doi):
    issue_part = {"@type": "PublicationVolume", "volumeNumber": volume,
                  "isPartOf": {"@type": "Periodical", "name": journal}}
    if issue:
        issue_part = {"@type": "PublicationIssue", "issueNumber": issue, "isPartOf": issue_part}
    return key, {
        "@type": "ScholarlyArticle",
        "@id": "https://doi.org/" + doi,
        "headline": title,
        "name": title,
        "author": people(*authors),
        "datePublished": year,
        "isPartOf": issue_part,
        "pagination": number,
        "identifier": {"@type": "PropertyValue", "propertyID": "DOI", "value": doi},
        "url": "https://doi.org/" + doi,
        "inLanguage": "en",
    }


WORKS = dict([
    article("ijb2026",
            "Changes in temperature, rainfall and snow cover during the reproductive "
            "season of Arctic-breeding birds",
            ["me", "N. Tsakali", "H. Linssen", "T. K. Lameris", "B. A. Nolet", "R. Bintanja"],
            "2026", "International Journal of Biometeorology", "70", "11", "280",
            "10.1007/s00484-026-03348-5"),
    article("jae2026",
            "Snowmelt predicts earlier breeding across the latitudinal range of an Arctic "
            "nesting seabird, the Little Auk (Alle alle)",
            ["M. Syposz", "Ø. Varpe", "S. Descamps", "J. Fort", "D. Grémillet", "A. Harding",
             "D. Jakubas", "D. Kidawa", "me", "H. Strøm", "T. S. L. Versluijs",
             "K. Wojczulanis-Jakubas"],
            "2026", "Journal of Animal Ecology", "95", "7", "1248–1259",
            "10.1111/1365-2656.70287"),
    article("jbi2026",
            "Nutrient Peak Shifts in the Arctic: Implications for Migratory Herbivores "
            "Under Climate Change",
            ["me", "J. Limpens", "T. K. Lameris", "B. A. Nolet", "R. Bintanja"],
            "2026", "Journal of Biogeography", "53", "2", "e70168",
            "10.1111/jbi.70168"),
    article("geb2025",
            "Simulating and Analysing Seabird Flyways: An Approach Combining Least-Cost "
            "Path Modelling and Machine Learning",
            ["me", "M. A. Verhoeven", "M. J. J. E. Loonen", "R. Bintanja"],
            "2025", "Global Ecology and Biogeography", "34", "2", "e70016",
            "10.1111/geb.70016"),
    article("cce2023",
            "Arctic tern flyways and the changing Atlantic Ocean wind patterns",
            ["me", "M. J. J. E. Loonen", "R. Bintanja"],
            "2023", "Climate Change Ecology", "6", None, "100076",
            "10.1016/j.ecochg.2023.100076"),
    article("srep2025",
            "The time of emergence of Arctic warming, wetting and sea ice melting",
            ["N. Tsakali", "M. Kolbe", "R. Bintanja", "me"],
            "2025", "Scientific Reports", "15", None, "12626",
            "10.1038/s41598-025-96607-1"),
    article("geo2019",
            "Validation of Stratification-Driven Phytoplankton Biomass and Nutrient "
            "Concentrations in the Northeast Atlantic Ocean as Simulated by EC-Earth",
            ["me", "R. Bintanja", "A. G. J. Buma", "C. P. D. Brussaard", "M. Gröger",
             "J. Hieronymus", "W. H. van de Poll"],
            "2019", "Geosciences", "9", "10", "450",
            "10.3390/geosciences9100450"),
])
WORKS["thesis"] = {
    "@type": "Thesis",
    "@id": "https://research.rug.nl/nl/publications/climate-models-and-arctic-migratory-birds-bridging-scales-variabi/",
    "name": "Climate Models and Arctic Migratory Birds: Bridging Scales, Variability, and Uncertainty at the Climate-Ecology Interface",
    "author": ME,
    "datePublished": "2026",
    "inSupportOf": "PhD",
    "sourceOrganization": {"@type": "CollegeOrUniversity", "name": "University of Groningen"},
    "url": "https://research.rug.nl/nl/publications/climate-models-and-arctic-migratory-birds-bridging-scales-variabi/",
    "inLanguage": "en",
}
FLYWAY_TITLE = ("Simulating and analysing seabird flyways: an approach combining "
                "least-cost path modelling and machine learning")
WORKS["flyway-data"] = {
    "@type": "Dataset",
    "@id": "https://doi.org/10.5281/zenodo.14825746",
    "name": f'Data for "{FLYWAY_TITLE}"',
    "description": "Data behind Skyllas et al. (2025), Global Ecology and Biogeography.",
    "creator": ME,
    "datePublished": "2025-02-06",
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "url": "https://doi.org/10.5281/zenodo.14825746",
    "isBasedOn": {"@id": "https://doi.org/10.1111/geb.70016"},
}
WORKS["flyway-code"] = {
    "@type": "SoftwareSourceCode",
    "@id": "https://doi.org/10.5281/zenodo.14825789",
    "name": f'Scripts for "{FLYWAY_TITLE}"',
    "description": "Analysis notebooks for Skyllas et al. (2025): route simulation, "
                   "path statistics and regression.",
    "author": ME,
    "datePublished": "2025-02-06",
    "publisher": {"@type": "Organization", "name": "Zenodo"},
    "license": "https://creativecommons.org/licenses/by/4.0/",
    "programmingLanguage": ["R", "Python"],
    "url": "https://doi.org/10.5281/zenodo.14825789",
}

# One plain sentence per paper: what it found. Approved by the maintainer;
# change them only with their say. They go into the JSON-LD "abstract" and
# into llms.txt, not into publications.bib.
SUMMARIES = {
    "ijb2026": "In idealised EC-Earth simulations with doubled CO₂ (about 6 °C of global "
               "warming), the Arctic snow-free season lengthens by about two months (snowmelt "
               "28 days earlier, snow onset 36 days later), while extremely wet days in the "
               "breeding season become two to six times more frequent depending on the region, "
               "so a longer breeding season comes with more exposure to rainfall extremes.",
    "jae2026": "At four Arctic colonies, Little Auks hatched earlier in years when snow melted "
               "earlier at the breeding site, showing that a land-based cue, access to "
               "snow-free nesting crevices, shapes the breeding timing of this marine bird.",
    "jbi2026": "CMIP6 projections show the seasonal peak in Arctic plant quality advancing "
               "across most of the Arctic, by up to 19 days in European and western Russian "
               "tundra by 2100, so several long-distance migratory birds may be mismatched "
               "with it by mid-century.",
    "srep2025": "Across 15 climate models under a high-emissions scenario (SSP5-8.5), Arctic "
                "sea ice thickness and air temperature are projected to emerge from natural "
                "variability first (around 2033–2051), followed by sea ice cover and, from 2077, "
                "rainfall and total precipitation.",
    "geb2025": "A least-cost model reproduced most tracked Arctic tern flyways across the "
               "Atlantic (median error about 530 km): Svalbard terns' routes were best "
               "explained by wind support and minimised effort, while Dutch terns' routes "
               "were best explained by distance and food and minimised time.",
    "cce2023": "Tracks of 72 Arctic terns showed that Svalbard birds had steady wind support "
               "(around 3 m/s) and drifted with crosswinds, while Dutch birds had almost no "
               "wind support and mostly compensated, so the two populations may respond "
               "differently to future changes in Atlantic winds.",
    "geo2019": "Compared with Northeast Atlantic observations, EC-Earth-NEMO simulated the "
               "phytoplankton spring bloom poorly north of 55° N because its surface ocean was "
               "too fresh and its mixed layer too shallow; better vertical mixing corrected "
               "this, showing that subpolar blooms are sensitive to surface freshening.",
}
for _k, _v in SUMMARIES.items():
    WORKS[_k]["abstract"] = _v

ALL_PUBS = ["ijb2026", "jae2026", "jbi2026", "srep2025", "geb2025", "cce2023", "geo2019", "thesis"]

# page -> (schema.org page type, works the page presents)
PAGES = {
    "index.html": ("WebPage", []),
    "nl/index.html": ("WebPage", []),
    "cv.html": ("ProfilePage", ALL_PUBS),
    "nl/cv.html": ("ProfilePage", ALL_PUBS),
    "contact.html": ("ContactPage", []),
    "nl/contact.html": ("ContactPage", []),
    "projects.html": ("CollectionPage", []),
    "nl/projects.html": ("CollectionPage", []),
    "projects/arctic-climate.html": ("WebPage", ["ijb2026", "jbi2026", "thesis", "jae2026"]),
    "projects/arctic-tern-winds.html": ("WebPage", ["cce2023"]),
    "projects/flyway-model.html": ("WebPage", ["geb2025", "flyway-data", "flyway-code"]),
    "projects/geese-wind.html": ("WebPage", []),
    "projects/kalymnos-climbing.html": ("WebPage", []),
    "projects/north-atlantic-bloom.html": ("WebPage", ["geo2019"]),
    "projects/arctic-emergence.html": ("WebPage", ["srep2025"]),
    "projects/phd-thesis.html": ("WebPage", ["thesis", "cce2023", "geb2025", "jbi2026", "ijb2026"]),
}


def block(path, page_type, keys, html):
    lang = "nl" if path.startswith("nl/") else "en"
    url = SITE + ("" if path == "index.html" else path.replace("index.html", ""))
    title = re.search(r"<title>(.*?)</title>", html, re.S).group(1)
    title = title.replace("&amp;", "&")
    page = {"@type": page_type, "@id": url, "url": url, "name": title,
            "inLanguage": lang, "isPartOf": {"@id": SITE + "#website"}}
    if page_type == "ProfilePage":
        page["mainEntity"] = ME
    else:
        page["author"] = ME
    if keys:
        page["about" if page_type == "WebPage" else "mentions"] = [{"@id": WORKS[k]["@id"]} for k in keys]
    graph = [page, PERSON] + [WORKS[k] for k in keys]
    if path in ("index.html", "nl/index.html"):
        graph.insert(0, {"@type": "WebSite", "@id": SITE + "#website", "url": SITE,
                         "name": "Nomikos Skyllas", "inLanguage": ["en", "nl"],
                         "publisher": ME})
    data = json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=1)
    return f'{START}\n  <script type="application/ld+json">\n{data}\n  </script>\n  {END}'


BIB_KEYS = {"ijb2026": "skyllas2026changes", "jae2026": "syposz2026snowmelt",
            "jbi2026": "skyllas2026nutrient", "srep2025": "tsakali2025emergence",
            "geb2025": "skyllas2025flyways", "cce2023": "skyllas2023tern",
            "geo2019": "skyllas2019validation"}
BIB_TITLES = {"jae2026": "Snowmelt predicts earlier breeding across the latitudinal range "
                         "of an Arctic nesting seabird, the Little Auk (\\textit{Alle alle})"}
PUB_ORDER = ["ijb2026", "jae2026", "jbi2026", "srep2025", "geb2025", "cce2023", "geo2019"]


def author_names(work):
    for a in work["author"]:
        yield "Nomikos Skyllas" if a is ME else a["name"]


def bib_name(name):
    if name == "Nomikos Skyllas":
        return "Skyllas, Nomikos"
    parts = name.split()
    given = [t for t in parts if t.endswith(".")]
    return " ".join(parts[len(given):]) + ", " + " ".join(given)


def short_authors(work):
    names = [bib_name(n).split(",")[0] for n in author_names(work)]
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " & " + names[-1]


def venue(work):
    part = work["isPartOf"]
    issue = part.get("issueNumber")
    vol = part if not issue else part["isPartOf"]
    return vol["isPartOf"]["name"], vol["volumeNumber"], issue


def write_bib():
    out = ["% Publications of Nomikos Skyllas (https://nskyllas.nl/).",
           "% Generated by tools/structured_data.py; do not edit by hand.", ""]
    for k in PUB_ORDER:
        w = WORKS[k]
        journal, vol, issue = venue(w)
        fields = [("author", " and ".join(bib_name(n) for n in author_names(w))),
                  ("title", "{" + BIB_TITLES.get(k, w["name"]) + "}"),
                  ("journal", journal), ("year", w["datePublished"]), ("volume", vol)]
        if issue:
            fields.append(("number", issue))
        pages = w["pagination"].replace("–", "--")
        fields += [("pages" if "--" in pages else "eid", pages),
                   ("doi", w["identifier"]["value"])]
        out.append(f"@article{{{BIB_KEYS[k]},")
        out += [f"  {f} = {{{v}}}," for f, v in fields]
        out += ["}", ""]
    t = WORKS["thesis"]
    out += ["@phdthesis{skyllas2026thesis,", "  author = {Skyllas, Nomikos},",
            f"  title = {{{{{t['name']}}}}},", "  school = {University of Groningen},",
            "  year = {2026},", f"  url = {{{t['url']}}},", "}", ""]
    Path("publications.bib").write_text("\n".join(out), encoding="utf-8")
    print("wrote publications.bib")


def write_llms_publications():
    lines = ["## Publications", "",
             "Peer-reviewed journal papers, newest first, each with one sentence on what it found. "
             "BibTeX: https://nskyllas.nl/publications.bib", ""]
    for k in PUB_ORDER:
        w = WORKS[k]
        journal, vol, issue = venue(w)
        ref = f"{journal} {vol}" + (f"({issue})" if issue else "") + f", {w['pagination']}"
        lines.append(f"- [{w['name']}]({w['url']}): {short_authors(w)} ({w['datePublished']}), "
                     f"{ref}. {w['abstract']}")
        if k == "geb2025":
            lines[-1] += (" Data: https://doi.org/10.5281/zenodo.14825746. "
                          "Notebooks: https://doi.org/10.5281/zenodo.14825789.")
    t = WORKS["thesis"]
    lines += [f"- [{t['name']}]({t['url']}): doctoral thesis, University of Groningen (2026).", ""]
    f = Path("llms.txt")
    text = f.read_text(encoding="utf-8")
    text = re.sub(r"## Publications\n.*?(?=\n## )", "\n".join(lines), text, flags=re.S)
    f.write_text(text, encoding="utf-8")
    print("wrote llms.txt")


def main():
    for path, (page_type, keys) in PAGES.items():
        f = Path(path)
        html = f.read_text(encoding="utf-8")
        new = block(path, page_type, keys, html)
        if START in html:
            html = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda _: new, html, flags=re.S)
        else:
            html = html.replace("</head>", f"  {new}\n</head>", 1)
        f.write_text(html, encoding="utf-8")
        print("wrote", path)
    write_bib()
    write_llms_publications()


if __name__ == "__main__":
    main()
