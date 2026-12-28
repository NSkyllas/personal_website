# Personal Website — Final Design & Build Brief

## 1. Purpose

Build a personal portfolio website for **Nomikos Skyllas** using GitHub Pages.

The site should present Nomikos as an **independent ecology-data professional** working across:

- ecological data science
- GIS and spatial analysis
- ecological modelling
- climate/environmental data
- scientific computing
- data pipelines and decision-support tools

The site is not primarily an academic homepage, and it is not yet a consultancy sales site.

The core goal is to show **real work, methods, outputs, and technical depth** through a small number of strong project case studies.

---

# 2. Positioning (revised December 2026)

Primary identity:

**Nomikos Skyllas**  
**Environmental scientist · Ecological modelling · Scientific computing**

The visual heading stays "Ecology · Data · Space". The page title keeps
"Ecology, Data & Spatial Modelling".

Nomikos is a scientist who develops computational methods and applies them to
real ecological problems. The site supports two overlapping career directions:

1. Academic research positions in climate science, quantitative ecology,
   movement ecology and environmental modelling.
2. Applied scientific positions in ecological data science, environmental
   modelling, scientific software and methodological development.

Background to convey:

- PhD at the University of Groningen, in collaboration with KNMI (completed
  2026): climate models and Arctic migratory birds, movement ecology, wind and
  migration modelling, least-cost flyways, climate variability, seasonal timing
  and uncertainty.
- Regelink Ecologie & Landschap since September 2025: quantitative ecology,
  ecological and statistical modelling, spatial analysis and GIS, statistical
  methodology, scientific computing, environmental data processing and
  reusable tools and workflows.

The doctoral research and the applied work should read as one trajectory.

Do not present Nomikos primarily as:
- a generic software developer
- a GIS technician
- an IT manager
- a business consultant
- a generic data scientist

Describe the Regelink role through actual responsibilities. Do not invent job
titles, management or leadership roles, budgets, supervision or client
ownership, and do not present planned work as completed. Section 21 (employer
privacy) still applies to project material.

On project pages, keep published research, manuscripts in preparation and
independent projects clearly distinguished. State individual contribution only
where it is established; author lists and publication venues come from the
publisher record.

---

# 2a. Design revision (December 2026)

The original v1 design was too quiet. The site now uses a bolder editorial
direction. Where this section conflicts with sections 3, 5, 6 or 7, this
section wins.

- Display type: League Gothic (condensed, uppercase) for page titles and section
  headings. The homepage opens with one full-width headline.
- Footer watermark: the name in Greek, Νομικός Σκυλλάς, in mixed case with the
  stress on the final alpha. Capitals (ΝΟΜΙΚΟΣ ΣΚΥΛΛΑΣ) were tried and rejected.
  Font: Noto Sans Display ExtraCondensed SemiBold, Greek subset only, because
  League Gothic has no Greek glyphs.
- Background: faint topographic contour lines (`assets/images/contours.svg`,
  7% opacity) behind the top of every page, fading out below the header area;
  hidden in print. Generated from synthetic terrain by `tools/contours.py`.
  A Voronoi cell mesh with leaf veins was mocked up and not chosen.
- Language switch (NL/EN) sits next to the name, not in the tab row.
- Case studies for every first- or last-author paper; the thesis page summarises
  chapter 1 (introduction) and chapter 6 (synthesis). Co-authored papers the
  user did not lead get a brief mention instead (Little Auk, on the Arctic
  climate page). Figures for the 2019 and 2025 pages: `tools/paper_figs.py`.
- Homepage coordinates are rounded (52°N 5°E); the city stays.
- Project pages keep League Gothic headings like the rest of the site. Georgia
  serif headings were tried and rejected.
- Body type: Inter Tight. Metadata: JetBrains Mono. All fonts are self-hosted in
  `assets/fonts/` (SIL Open Font License); no requests to Google Fonts.
- Large statement paragraphs (about 2–3rem) are used for the intro and key
  section text.
- Split sections: display heading on the left, content on the right, separated by
  thin dividers. Project pages and the CV use the same split.
- Project rows: a warm off-white panel (kicker, title, summary, method tags)
  beside the real figure in a dark rounded panel.
- Areas of work: rounded tiles with a small rust line mark, text first.
- Pill buttons for primary links; outlined pill tags for methods.
- Footer: small metadata row plus the faded oversized Greek name.
- Languages: English at `/`, Dutch at `/nl/` (homepage, projects overview, CV,
  contact; case studies English only). EN | NL switch at the end of the nav.
- Still avoided: animation, scroll effects, stock imagery, profile photo,
  skill bars, frameworks.

---

# 3. Overall visual direction

The visual direction should be:

- dark
- scientific
- editorial
- cartographic
- minimal
- calm
- precise
- professional
- slightly personal

The site should feel closer to:

- a modern scientific atlas
- an editorial research publication
- a field notebook
- a carefully designed technical report

It should NOT feel like:

- a startup landing page
- a SaaS product
- a flashy developer portfolio
- a corporate consulting website
- a generic academic template
- a personal branding site

---

# 4. Dark design system

Use a dark theme by default.

Avoid pure black and pure white.

Suggested palette:

## Background
Primary:
`#181b1d`

Alternative dark surfaces:
`#1f2326`
`#24282b`

## Primary text
Warm off-white:
`#e8e3da`

## Secondary text
Muted grey:
`#a7abad`

## Borders / dividers
Low-contrast grey:
`#34393c`

## Accent
Use one restrained earthy accent as the primary accent.

Preferred:
Muted rust:
`#bd7046`

Alternative accents:
Ochre:
`#b99552`

Olive:
`#89936d`

Do not use:
- neon colors
- electric blue
- strong gradients
- high-saturation UI elements

Accent use should be sparse:
- links
- hover states
- metadata highlights
- small rules or labels

---

# 5. Typography

Typography should carry much of the site's visual identity.

Use:
- a highly readable sans-serif for body text
- optionally a restrained serif or editorial display font for major headings
- monospace for small technical metadata only

Typography should feel:
- serious
- contemporary
- editorial
- technical without becoming "developer aesthetic"

Avoid:
- giant hero text
- excessive uppercase
- heavy bold everywhere
- decorative fonts
- oversized headings that dominate the page

## Hierarchy

H1:
- strong
- restrained
- large enough to establish hierarchy
- not full-screen

H2:
- editorial section heading
- clear but understated

Body:
- highly readable
- generous line height
- comfortable on dark background

Captions:
- small
- muted
- precise

Metadata:
- small monospace
- low visual weight

---

# 6. Layout

Main content width:
Approximately `850–950px`

Long-form text:
Approximately `700–800px`

Figures and maps:
May extend significantly wider than text.

Large images should often be:
- full-width within the main container
- visually dominant
- separated from text with generous spacing

The site should use:
- generous vertical spacing
- clean alignment
- subtle divider lines
- very little boxed UI

Avoid:
- grids of rounded cards
- excessive borders
- floating panels
- large empty decorative sections

---

# 7. Homepage

The homepage should be richer than a minimal landing page, but still restrained.

## Structure

### A. Intro / hero

Display:

**Nomikos Skyllas**

**Ecology, Data & Spatial Modelling**

Then a 2–3 sentence introduction.

Suggested direction:

> I work on ecological problems that require data, modelling, GIS and scientific computing. My work ranges from climate and movement ecology to spatial inventories, environmental data pipelines and decision-support tools.

Do not use:
- profile photo
- giant portrait
- full-screen hero
- animated background
- video background
- typing animation
- slogans

---

### B. Selected work

This is the most important part of the homepage.

Show 3 flagship projects.

Each project should have:
- one large visual
- project title
- short summary
- small metadata line
- link to full project page

Preferred order:

1. Kalymnos Climbing GIS Inventory
2. Migratory Flyway Model
3. Arctic Climate & Migratory Birds

The project images should be real outputs whenever possible.

Examples:
- GIS map
- migration route map
- climate / seasonal timing figure
- scientific diagram
- satellite or terrain visual

Do not use stock images.

---

### C. Areas of work

A compact section showing:

- Ecological modelling
- GIS & spatial analysis
- Data pipelines
- Climate & environmental data
- Scientific computing
- Decision-support tools

This should not look like a "skills badge" section.

Use text, not icons.

---

### D. Professional background

Short section explaining:
- current applied ecological work
- previous PhD/research background
- transition between science and applied ecological data work

Keep concise.

Do not make the homepage read like a CV.

---

### E. CV and contact links

Include:

- View CV
- Download CV as PDF
- GitHub
- LinkedIn
- Email

---

# 8. Navigation

Visible navigation:

- Home
- Projects
- CV
- Contact

Keep navigation:
- horizontal on desktop
- simple on mobile
- subtle
- consistent

No dropdown menus.

Future navigation items may include:

- Notes
- Services

Do NOT show these in v1.

---

# 9. Projects overview page

The Projects page should display all public projects.

Avoid generic card grids.

Preferred layout:
- large project visual
- metadata
- title
- concise description
- link

Projects may alternate layout subtly, but consistency matters more than variety.

Initial projects:

## Kalymnos Climbing GIS Inventory

## Migratory Flyway Model

## Arctic Climate & Migratory Birds

Do not publish employer-specific Regelink projects unless explicitly approved.

---

# 10. Project page structure

Each project page should feel like a concise scientific case study.

Recommended structure:

1. Project title
2. One-sentence summary
3. Metadata
4. Hero figure / map
5. Context
6. Problem
7. Approach
8. Data / methods
9. Results
10. Why it matters
11. Technical details
12. Tools / stack
13. Optional external links

Not every project needs every heading.

Adapt where necessary.

---

# 11. Project metadata

Use subtle monospace metadata.

Examples:

`Kalymnos, Greece · GIS inventory · 2026`

`Migration ecology · Mechanistic modelling · Python`

`Climate modelling · CMIP6 · Arctic ecology`

Metadata may include:
- location
- year
- project type
- methods
- technologies

Do not overuse tags.

---

# 12. Figures and maps

Figures are central to the site.

Use:
- large images
- full-width maps
- plots
- diagrams
- real analysis outputs

Figures should often be visually more prominent than surrounding text.

Every figure should have:
- meaningful alt text
- concise caption
- optional source / method note

Captions should be:
- small
- muted
- factual

Allow figures to extend wider than long-form text.

---

# 13. Interactivity

The site may include restrained interaction.

Allowed interactions:

## Image lightbox
Clicking large figures may open them at larger size.

## Interactive maps
Use where genuinely useful.

Examples:
- Kalymnos GIS map
- spatial data explorer

## Expandable technical details
Long technical sections may use a simple disclosure component.

Example:
`Technical details`

## Hover states
Subtle:
- underline
- opacity
- color shift
- slight image emphasis

Do NOT use:
- scroll animations
- parallax
- animated backgrounds
- page transition effects
- motion-heavy UI
- animation libraries unless absolutely necessary

Interactivity should help users inspect work, not decorate the site.

---

# 14. Kalymnos project

Public project title:

**Kalymnos Climbing GIS Inventory**

Subtitle direction:

**Building an auditable geospatial inventory of climbing areas, approach paths, parking, and land parcels**

Important themes to foreground:

- source-ranked geospatial integration
- data provenance
- audit trail
- confirmed vs inferred locations
- terrain-based candidate generation
- cadastral parcel intersection
- review workflow
- reproducible processing

Do NOT frame it as:
- a climbing app
- a route-finding product
- a consumer tourism tool

The goal is documentation and decision-support.

Candidate crags must always be clearly described as:
- inferred
- unconfirmed
- separate from verified inventory

Do not publish copyrighted guidebook scans or text.

Ensure OpenStreetMap attribution where OSM-derived data is displayed.

---

# 15. Flyway project

Public project title:

**Migratory Flyway Model**

Main themes:
- migration as an optimisation problem
- environmental constraints
- wind support
- energy / time trade-offs
- food availability
- mechanistic modelling
- comparison with observed movement

Use:
- route maps
- model diagrams
- environmental fields
- results plots

Keep explanation accessible to non-specialists.

Technical details may appear lower on the page.

---

# 16. Arctic climate project

Public project title:

**Arctic Climate & Migratory Birds**

Main themes:
- climate change
- snowmelt
- vegetation timing
- reproductive windows
- variability
- extremes
- ecological consequences

Use:
- maps
- seasonal timing plots
- climate projections
- diagrams

Avoid oversimplifying results into generic climate-change messaging.

Focus on:
- timing
- ecological constraints
- spatial differences
- variability
- uncertainty

---

# 17. CV page

The CV page should look editorial rather than like a résumé template.

Sections:

- Professional profile
- Professional experience
- Education
- Technical and research skills (one section, seven categories; replaces the
  former separate expertise and tools sections)
- Selected projects
- Selected publications
- Manuscripts in preparation (verified details only; no invented title,
  journal or status)

Use:
- clear dates
- muted metadata
- restrained typography
- strong hierarchy

Avoid:
- skill bars
- percentages
- proficiency ratings
- icon grids
- logo walls

Include:

**Download CV as PDF**

The PDF should be linked from the CV page.

---

# 18. Contact page

Keep minimal.

Include:
- email
- GitHub
- LinkedIn

No contact form needed.

No marketing copy.

---

# 19. Future Notes / Writing section

The site architecture should allow adding a future section called:

**Notes**

Possible future topics:
- ecological modelling
- uncertainty
- GIS workflows
- model validation
- climate/ecology
- scientific computing
- applied ecology

Do not expose this section in v1.

Do not create placeholder pages.

---

# 20. Future Services section

The architecture should allow a future:

**Services**

But do not create or expose it now.

Nomikos is not yet publicly advertising consultancy services.

The portfolio should demonstrate capability without explicit sales language.

---

# 21. Employer privacy rules

Regelink Ecologie & Landschap may be mentioned in:
- CV (including a general description of responsibilities)
- professional background
- experience

Do NOT publish detailed Regelink-specific projects, datasets, maps, internal tools, methods, screenshots, clients, or workflows unless Nomikos explicitly marks them as approved for publication.

Default assumption:

**Regelink project material is private.**

If there is uncertainty, omit it.

---

# 22. Content style

Writing should be:

- concise
- factual
- accessible
- technically credible
- modest
- precise

Prefer:
- concrete problems
- actual methods
- real outputs
- what was learned
- why the work matters

Avoid phrases such as:
- passionate about
- cutting-edge
- innovative
- results-driven
- thought leader
- leveraging synergies
- transforming the future
- expert in everything

No generic personal-branding language.

---

# 23. Technical depth

Main project narrative:
Readable to a broad professional audience.

Technical details:
Available further down the page.

Use progressive depth:

1. clear summary
2. main approach
3. results
4. optional technical details

Do not front-load pages with implementation details.

---

# 24. Technical implementation

Preferred stack:

- HTML
- CSS
- minimal JavaScript

Use JavaScript only for:
- lightbox
- interactive map
- simple expandable sections
- small usability enhancements

Do not introduce:

- React
- Vue
- Angular
- Next.js
- Tailwind
- Bootstrap
- unnecessary frameworks
- large JavaScript dependencies

The site should work reliably on GitHub Pages.

---

# 25. Maintainability

The site should be easy to edit manually.

Prefer:
- simple HTML
- readable CSS
- clearly named classes
- minimal dependencies
- predictable file structure

Avoid abstraction for its own sake.

Do not create:
- component systems
- templating frameworks
- build pipelines

unless there is a concrete maintenance benefit.

---

# 26. Suggested file structure

```text
/
├── index.html
├── projects.html
├── cv.html
├── contact.html
├── SITE_BRIEF.md
│
├── projects/
│   ├── kalymnos-climbing.html
│   ├── flyway-model.html
│   └── arctic-climate.html
│
├── content/
│   ├── home.md
│   ├── projects.md
│   ├── cv.md
│   ├── kalymnos-climbing.md
│   ├── flyway-model.md
│   └── arctic-climate.md
│
├── assets/
│   ├── css/
│   │   └── style.css
│   │
│   ├── js/
│   │   └── main.js
│   │
│   ├── images/
│   │   ├── kalymnos/
│   │   ├── flyway/
│   │   └── arctic/
│   │
│   └── documents/
│       └── cv.pdf
│
└── README.md
```

The exact structure may be adjusted if there is a clear reason.

---

# 27. Responsive design

The site must work well on:

- desktop
- tablet
- mobile

On small screens:
- figures should remain readable
- navigation should remain simple
- text should not become cramped
- metadata may wrap naturally

Do not hide important content on mobile.

---

# 28. Accessibility

Ensure:

- semantic HTML
- sufficient color contrast
- keyboard navigation
- visible focus states
- meaningful alt text
- readable font sizes
- descriptive links
- no information conveyed by color alone

Reduced-motion preferences should be respected.

---

# 29. Metadata / SEO

Each page should have:

- meaningful page title
- meta description
- canonical title structure
- Open Graph title
- Open Graph description
- optional Open Graph image

Example:

`Kalymnos Climbing GIS Inventory | Nomikos Skyllas`

Keep SEO natural.

Do not keyword-stuff.

---

# 30. Footer

Use a very small footer.

Possible content:

`Nomikos Skyllas · Utrecht, Netherlands`

and/or

`Built with HTML, CSS and GitHub Pages`

Keep subtle.

Do not make the footer visually dominant.

---

# 31. Source documents

The repository may contain markdown files and other documents previously prepared for this website.

Treat these as source material.

When multiple documents overlap:

1. Preserve factual accuracy.
2. Prefer the most recent version.
3. Follow SITE_BRIEF.md for structure and design.
4. Do not invent missing information.
5. Do not expose private employer material.
6. Do not rewrite technical meaning merely to make text sound more polished.

If two files clearly conflict, preserve the safer/more conservative interpretation.

---

# 32. Implementation process

When first building the site:

1. Inspect all relevant repository files.
2. Identify existing content and assets.
3. Preserve useful existing work.
4. Build a coherent site-wide layout.
5. Implement shared styling.
6. Build homepage.
7. Build projects overview.
8. Build project pages.
9. Build CV.
10. Build contact page.
11. Add restrained interactions.
12. Test internal links.
13. Test responsive layout.
14. Check accessibility basics.
15. Check for placeholder text.
16. Check privacy rules.
17. Do a final consistency pass.

Do not blindly overwrite existing content.

---

# 33. Design priorities

Use this priority order when making decisions:

1. Clarity
2. Quality of project presentation
3. Figures and maps
4. Readability
5. Technical credibility
6. Visual consistency
7. Maintainability
8. Interactivity
9. Decorative styling

Never sacrifice clarity for aesthetics.

---

# 34. Final design test

Before considering the site complete, ask:

Does this look like the website of someone who can take a difficult ecological problem and turn it into a rigorous spatial/data/modelling workflow?

If yes, the design is working.

If it instead looks like:
- a generic developer portfolio
- an academic staff page
- a startup
- a design agency
- a CV pasted into HTML

then revise it.

---

# 35. Codex behaviour

When working on this repository:

- follow this brief as the primary source of truth
- inspect existing files before making changes
- preserve factual content
- do not overdesign
- do not introduce new frameworks
- do not expose private employer material
- use real project figures rather than decorative imagery
- prefer simple implementations
- keep the dark scientific/editorial aesthetic consistent
- make large maps and figures visually important
- use restrained earthy accents
- use monospace metadata sparingly
- keep technical detail available without overwhelming the main narrative

When uncertain:

**choose the simpler, more conservative, more readable implementation.**
