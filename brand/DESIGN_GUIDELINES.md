# Noetarium design guidelines

**Status:** Identity v1.0.0 is approved: the five emblems and the canonical palette (see [`IDENTITY.md`](IDENTITY.md)). Items marked **Approved** come from that identity or from other Noetarium decisions. Everything else in this document is a **Proposed** default that may change, including the functional color roles, typography, layout and accessibility criteria.

It is written to be followed by people and by AI tools building Noetarium pages. Where it is precise, follow it exactly. Where it leaves room, choose the quieter option.

## Contents

1. [Purpose and scope](#1-purpose-and-scope)
2. [Character](#2-character)
3. [Rendering environments](#3-rendering-environments)
4. [Color](#4-color)
5. [Typography](#5-typography)
6. [Layout and spacing](#6-layout-and-spacing)
7. [Ornament and motifs](#7-ornament-and-motifs)
8. [Names, logos and artwork](#8-names-logos-and-artwork)
9. [Accents and other repositories](#9-accents-and-other-repositories)
10. [Light and dark themes](#10-light-and-dark-themes)
11. [Accessibility](#11-accessibility)
12. [Writing, documentation and diagrams](#12-writing-documentation-and-diagrams)
13. [Checklist for a new page](#13-checklist-for-a-new-page)

---

## 1. Purpose and scope

These guidelines govern Noetarium's public-facing organizational material: the GitHub organization profile, organization-level documentation, and any website or documentation site Noetarium controls.

They do **not** govern application interfaces. Another repository may adopt them, adapt them, or set them aside where its function requires (see [§9](#9-accents-and-other-repositories)).

The implementation lives in [`styles/tokens.css`](styles/tokens.css) and [`styles/noetarium.css`](styles/noetarium.css). If this document and the CSS disagree, raise an issue; do not silently follow either.

## 2. Character

**Proposed.** Noetarium's visual identity is a *contemporary, restrained dark academic* aesthetic: the impression of a modern academy of natural philosophy.

### Influences

- the proportions and restraint of fine academic printing and scholarly publications;
- engraved bookplates, star charts, astronomical instruments, and mathematical and scientific plates;
- architectural geometry: arches, compass-and-straightedge constructions, radial symmetry;
- classical Greek intellectual traditions and inscriptions;
- modernist and Bauhaus rigor: geometry with a purpose, composition over decoration.

### Qualities to aim for

| Aim for | Avoid |
| --- | --- |
| Deep ink-blue grounds, silver-white and ivory text, silver hairlines | Brown-and-sepia "dark academia", distressed paper or grunge textures |
| A scholarly serif for headings, a clear sans for reading | Blackletter, faux-handwriting, illegible display faces |
| Hairline rules, fine double frames, small geometric ornaments | Gothic tracery, Victorian clutter, medieval fantasy or role-playing-game motifs |
| Editorial columns, deliberate alignment, generous margins | Marketing heroes, card grids, pill buttons, oversized slogans |
| Flat color with at most one subtle tint | Gradients, glows, drop shadows, glassmorphism, parallax |
| Stillness; color transitions only | Decorative animation |
| Plain, precise language | Corporate SaaS tone, inflated claims |

The test: a page should feel like a well-printed scholarly volume that happens to be on a screen, not like a themed game or a product launch.

## 3. Rendering environments

Noetarium content is shown in two kinds of environment, with different capabilities.

### 3.1 Pages rendered by GitHub

The organization profile, READMEs, issues, pull requests and Markdown files are rendered by GitHub. GitHub strips custom CSS, scripts, `style` attributes and web fonts. **These pages cannot use the stylesheets or the fonts.** Do not try to work around the sanitizer, and do not render text as images to control typography.

Express the identity there through:

- **Structure and hierarchy:** one `#` heading, then `##` sections; short paragraphs; tables for comparisons.
- **Emblems:** the approved PNG exports, served from this repository. The Noetarium emblem leads (about 200 px wide). The other emblems stand alone in one unlabeled, centered row at about 72 px. Emblems have an ultramarine ground, so they read on both GitHub themes without separate variants. Always set `width` and `height` attributes, and descriptive alt text.
- **Restrained ornament:** the divider SVGs in `assets/ornaments/`, used sparingly.
- **Theme-aware images:** use `<picture>` with `prefers-color-scheme` so each theme gets the right variant:

  ```html
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="…/divider-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="…/divider-light.svg">
    <img src="…/divider-light.svg" alt="" width="480">
  </picture>
  ```

  Decorative images get empty `alt=""`. Meaningful images get real alternative text.
- **Centering:** `<div align="center">` (or `<p align="center">`) is supported and appropriate for a masthead, motto and dividers. Keep body text left-aligned.
- **Alerts:** GitHub's `> [!NOTE]`, `> [!IMPORTANT]` and `> [!WARNING]` blocks act as callouts.
- **Consistent terminology:** the name and motto exactly as in [§8](#8-names-logos-and-artwork).

Avoid badges, visitor counters, generated statistics cards and third-party image services.

### 3.2 Pages Noetarium renders

Websites, GitHub Pages sites and documentation sites that Noetarium builds can, and should, use the full system: load `tokens.css`, then optionally `noetarium.css`, and self-host fonts. Use the site generator or framework the site already has; do not introduce one only for styling. Map that tool's theme variables to the `--noe-*` tokens.

## 4. Color

### 4.1 Canonical brand palette

**Approved** (identity v1.0.0). The normative record is [`palettes/palettes.json`](palettes/palettes.json); `palettes.yaml` and `palettes.css` are equivalent forms.

| Token | Hex | Role |
| --- | --- | --- |
| Ultramarine (`background`) | `#17297A` | The emblems' ground and the primary identity color. Brand fields; light-theme links and focus |
| Highlight | `#DDE1E8` | Text on ultramarine; dark-theme body text |
| Silver | `#AFB8C4` | Secondary silver; dark-theme secondary text and accent headings |
| Ultramarine & Silver accent | `#8B99B4` | The default accent; default ornament color in the dark theme |

Alternative accents, used in place of the default with `data-brand`: Byzantine Silver `#9181B8`, Ultramarine & Champagne `#C3A477`, Glacial Silver `#83B8CF`, Patinated Silver `#659F95`.

### 4.2 Supporting neutrals

**Proposed.** Functional colors derived for page surfaces and contrast, defined in `styles/tokens.css`:

| Name | Hex | Role |
| --- | --- | --- |
| Midnight ink | `#10131D` | Dark page background |
| Deep indigo | `#181F33` | Dark surface: callouts, panels |
| Pewter | `#858D9D` | Decorative rules |
| Warm ivory | `#F4F1E8` | Light page background |
| Deep ink | `#192030` | Light-theme text |

Supporting values for links, borders, code and states are also defined in `tokens.css`. The identity package's optional `palettes/editorial.css` proposes a cooler light surface (`#F1F3F6`); this repository keeps warm ivory unless the owner prefers otherwise.

### 4.3 Use semantic tokens

Style with semantic tokens, never with raw hex values or palette primitives:

| Purpose | Token | Dark | Light |
| --- | --- | --- | --- |
| Page background | `--noe-color-bg` | Midnight ink | Warm ivory |
| Panel or callout | `--noe-color-surface` | Deep indigo | `#EAE6D9` |
| Body text | `--noe-color-text` | Highlight | Deep ink |
| Secondary text | `--noe-color-text-muted` | Silver | `#4A5163` |
| Links | `--noe-color-link` | `#9DB0EC` | Ultramarine |
| Buttons, selected controls | `--noe-color-interactive` (+ `-text`) | `#9DB0EC` on ink | Ultramarine with ivory |
| Focus ring | `--noe-color-focus` | `#8FA4F0` | Ultramarine |
| Control borders | `--noe-color-border` | `#5C6477` | `#6E7687` |
| Decorative hairlines | `--noe-color-rule` | `#2E3650` | `#C9C5B8` |
| Ornament | `--noe-color-ornament` | Accent | Ultramarine |
| Accent | `--noe-color-project-accent` | From `data-brand` | From `data-brand` |
| Brand field | `--noe-color-brand-field` with `--noe-color-on-brand` | Ultramarine with highlight | Ultramarine with highlight |
| Code background | `--noe-color-code-bg` | `#141A2B` | `#ECE8DC` |
| Success / warning / danger | `--noe-color-success` / `-warning` / `-danger` | verdigris / ochre / vermilion | darker equivalents |

### 4.4 Rules

1. **Ultramarine is not a text color on dark backgrounds.** It reaches only 1.4:1 on midnight ink. Use it there for brand fields and fills. On ivory it is the link color (11.4:1). Text on an ultramarine field uses the highlight (9.8:1).
2. **Pewter is decorative.** It falls just below 3:1 on ivory, so it must not be the only boundary of a control in the light theme; use `--noe-color-border`.
3. **Never rely on color alone.** Links are underlined in prose. States carry a text label ("Warning", "Error") or an icon with a text alternative.
4. **One accent at a time.** A page uses one accent, set with `data-brand`. The accents reach at least 3:1 on the dark background and on ultramarine, but not on ivory, so they are decorative only in the light theme. They are never used for body text. State colors appear only for actual states.
5. **No gradients** except as a barely perceptible tint on a large surface, and never behind text.

## 5. Typography

### 5.1 Roles

**Proposed.** Three faces, each with one job:

| Role | Typeface | Used for | Fallbacks |
| --- | --- | --- | --- |
| Display and editorial | **EB Garamond** | Titles, headings, motto, lede paragraphs, captions, blockquotes | Palatino Linotype, Palatino, Book Antiqua, Iowan Old Style, Noto Serif, Georgia, serif |
| Body and interface | **Source Sans 3** | Running text, navigation, labels, tables, forms | system-ui, Segoe UI, Noto Sans, Roboto, Helvetica Neue, Arial, sans-serif |
| Technical | **IBM Plex Mono** | Code, identifiers, data, keyboard input | JetBrains Mono, Source Code Pro, ui-monospace, SF Mono, Menlo, Consolas, DejaVu Sans Mono, monospace |

Mathematical notation uses `--noe-font-math` (STIX Two Math, Cambria Math, Latin Modern Math, Noto Sans Math). Greek text marked with `lang="grc"` or `lang="el"` uses `--noe-font-greek`.

Why these: EB Garamond is a scholarly old-style serif with full polytonic Greek and good legibility at heading sizes; Source Sans 3 is a humanist sans designed for long reading, and also covers polytonic Greek; IBM Plex Mono is calm and highly legible. All three are under the SIL Open Font License 1.1. Cormorant Garamond was not chosen: its fine hairlines suffer at heading sizes on screens.

### 5.2 Greek, mathematics and symbols

- Mark Greek with `lang="grc"` (ancient/polytonic) or `lang="el"` (modern). The motto is ancient Greek: `<span lang="grc">Φαντασίᾳ ζητοῦμεν</span>`.
- Store text in Unicode NFC. Check that the iota subscript (ᾳ) and circumflex (οῦ) render as single, correctly placed marks.
- IBM Plex Mono has no Greek. Greek in code falls back to the next monospace font that has it. Keep Greek out of code samples unless needed.
- Prefer real Unicode symbols (− × ≤ → ∑ ∫ ℝ) to ASCII approximations in prose. Use MathML or a math renderer for display mathematics.

### 5.3 Scale and rhythm

- Base size 17px (`1.0625rem`), line height 1.6, prose measure about 68 characters.
- Scale ratio 1.25 (major third): see `--noe-text-*`. The display size is fluid.
- Headings: H1 and H2 regular or medium weight in EB Garamond; H2 has a hairline beneath. H4 and small labels use Source Sans 3 in spaced small capitals (`--noe-tracking-caps`).
- Use italics, not bold, for emphasis in editorial text. Use bold sparingly for key terms.
- Do not set body text below 15px, captions below 13px, or long passages in all capitals.

### 5.4 Self-hosting fonts

The fonts are **not bundled** in this repository. A site that wants them should self-host WOFF2 files obtained from the type designers' official releases and include each font's `OFL.txt`. Do not load them from third-party font services, which send each visitor's address to that service.

```css
/* Load before tokens.css. Paths are examples. */
@font-face {
  font-family: "EB Garamond";
  src: url("/fonts/EBGaramond-Variable.woff2") format("woff2");
  font-weight: 400 800;
  font-style: normal;
  font-display: swap;
}
```

Subsetting is allowed by the OFL, but a modified font under a Reserved Font Name ("Source", "Plex") must not use that name. Keep subsets to unmodified official builds where possible.

## 6. Layout and spacing

- **Editorial column.** A single main column (`--noe-width-content`, about 46rem) with prose limited to `--noe-measure`. Wide tables and figures may extend to `--noe-width-wide`.
- **Spacing scale.** Use `--noe-space-1` to `--noe-space-9` (4px to 96px). Larger gaps separate sections; smaller gaps separate related items. Do not invent intermediate values.
- **Alignment.** Body text is left-aligned (never justified on screen). Mastheads, mottos and ornamental dividers may be centered.
- **Symmetry with restraint.** Symmetrical compositions suit title blocks and figures. Content flows asymmetrically, from a clear left edge.
- **Framing.** Prefer rules to boxes. Frame figures with a fine double hairline, in the manner of an engraved plate. Avoid nested boxes.
- **Navigation** is quiet: a single row of text links, with the current page marked by an underline in ornament color.
- **Corners.** Radii are 0 to 4px. No pill shapes.
- **Shadows.** None.
- **Responsive.** Layouts collapse to one column on narrow screens; tables scroll horizontally inside `.noe-table-scroll` rather than squeezing.

## 7. Ornament and motifs

**Proposed.** Ornament is drawn from celestial and architectural geometry and used sparingly.

Permitted motifs, in nonrepresentational form: the eight-pointed star made of two squares, circles and concentric rings, semicircular arches, radial constructions, hairline and double rules, small lozenges at rule ends, dotted arcs like the graduations of an instrument.

Rules:

1. **At most one ornament per screen-height,** typically a masthead rule or a section divider. Ornament marks a structural break; it never fills space.
2. **Thin strokes,** 0.6 to 1.2px at 1x, in `--noe-color-ornament` or `--noe-color-rule-strong`.
3. **Decorative only.** Ornaments are hidden from assistive technology (`alt=""`, `aria-hidden="true"`).
4. **Ornaments are not emblems.** Do not combine ornaments into a badge, seal or logo, and do not place a name inside one. That would create an unapproved emblem.
5. **No pictorial illustration** (owls, books, candles, columns, skulls) as ornament.

Available now: `assets/ornaments/divider-{dark,light}.svg` (a hairline with a small star) and the CSS `.noe-rule` divider. The earlier provisional masthead ornament was retired: the approved emblem now serves as the masthead.

## 8. Names, logos and artwork

### 8.1 Name and motto

**Established:**

- **Noetarium:** one word, capital N.
- **Motto:** **Φαντασίᾳ ζητοῦμεν**, in Greek only, marked with `lang="grc"`. Never give a translation or a Latin-alphabet transliteration, of this or any motto.
- **Other names:** name a body of work only where it has a public repository. Otherwise let its emblem stand alone, or refer to it in terms that do not reveal it as a distinct undertaking.
- **Show, don't tell:** do not explain the organization or its principles. Let the emblems, the motto and the work itself carry them.

### 8.2 Emblems

**Approved** (identity v1.0.0). Each emblem is a square on an ultramarine ground with a silver rounded-square frame, an eight-pointed guiding star and its own motifs. [`IDENTITY.md`](IDENTITY.md) is the authoritative usage guide. In summary:

- **Masters and exports.** `assets/logos/original/` holds the approved PNG masters, unchanged. Use `512/` or `256/` for presentation. The SVGs in `svg-draft/` are unapproved traces: never use them in place of the PNGs.
- **Integrity.** Keep the whole square and its native background. Do not stretch, crop the motif, recolor, outline, add shadows or gloss, alter the star, or give an emblem another emblem's palette.
- **Clear space** is about 8% of the emblem's width (`.noe-emblem` applies it).
- **Small sizes.** Use the unmodified emblem. Simplified micro-marks need approval first. No wordmarks are approved: set names as text.
- **Alt text** describes the emblem, for example "Emblem: an hourglass within nested frames above an open book…". It names the emblem only where §8.1 allows the name. Where the emblem sits beside its name as decoration, `alt=""` is acceptable.
- **Avatar.** The organization avatar uses `512/noetarium.png` and is set by an owner in organization settings. See [`README.md`](README.md#organization-avatar).
- Do not create other logos, seals or monograms.

## 9. Accents and other repositories

Other repositories share the vocabulary, not a uniform.

**Shared:** the ultramarine ground, highlight and silver; the emblems' frame and eight-pointed star; the type roles (display serif, reading sans, technical mono); the restraint; and the ink-and-ivory page grounds.

**Accents, approved:** each emblem has its own accent color (see [§4.1](#41-canonical-brand-palette)). To use one, set `data-brand="<slug>"` on `<html>` or a section, where the slug is the palette's key in `palettes/palettes.json`. `palettes.css` then sets `--brand-accent`, and tokens such as `--noe-color-project-accent` and the dark-theme ornament follow it. Links, focus and text keep the shared, contrast-checked colors. An accent never becomes a text color.

**Application interfaces** are exempt where the aesthetic would impair function. A visualization viewport may need a neutral, perceptually uniform or user-chosen background and colormaps; dense tools may need compact type and controls. Keep the identity in the surrounding frame and documentation.

Layouts and interface conventions beyond the emblem and accent are decided in each repository.

## 10. Light and dark themes

- **Both themes are first-class.** Dark (midnight ink) is the signature reading of the identity; light (warm ivory and deep ink) is the printed-page reading. Neither is an afterthought.
- **Default:** follow the reader's system preference (`color-scheme: light dark`). Offer an explicit override with `data-theme` on `<html>`. Remember the choice only with storage that involves no tracking.
- **Tokens, not duplicates:** every color token resolves with `light-dark()`, so a component is written once.
- **Images:** provide dark and light variants of artwork that depends on the background, or use transparent artwork that works on both.
- **Print** uses black on white, removes navigation and backgrounds, and shows link URLs.

## 11. Accessibility

The identity is subordinate to legibility and use. Target **WCAG 2.2 AA**.

- **Contrast:** body and secondary text at least 4.5:1; large text, control borders, focus indicators and meaningful graphics at least 3:1. All text tokens in `tokens.css` meet these in both themes; check any new value.
- **Focus:** every interactive element shows a visible 3px focus ring (`--noe-focus-ring`) with an offset. Never remove outlines without a replacement.
- **Keyboard:** everything works with the keyboard; offer a "Skip to content" link (`.noe-skip-link`); scrollable code blocks get `tabindex="0"` and a label.
- **Structure:** one `h1`; headings in order; landmarks (`header`, `nav`, `main`, `footer`); lists and tables marked up as such, with `scope` on header cells.
- **Language:** set `lang` on `<html>` and on passages in other languages.
- **Images:** meaningful images and diagrams have alternative text that conveys their content; decorative images use `alt=""`.
- **Motion:** none by default. Any future animation respects `prefers-reduced-motion`.
- **Zoom and reflow:** content reflows at 320 CSS pixels wide and at 200% text size without loss.
- **Forced colors:** ornaments and callout rules fall back to system colors.

## 12. Writing, documentation and diagrams

### Voice

- Show, don't tell. Do not describe the organization, its character or its principles; let the work demonstrate them.
- Plain language first; a specialized term only when it names a real distinction, explained before it is relied on.
- Distinguish evidence from interpretation, and identify the source and status of important claims.
- Do not state maturity, release status, features or dates that have not been published. Approval of a concept, ontology or specification is not evidence that software exists.
- Say "provisional", "experimental" or "proposed" when that is the truth.
- Use American spelling.

### Documentation pages

- Start with what the thing is and who it is for, in one or two sentences.
- Use tables for comparisons, numbered lists for procedures, callouts for genuine notes and warnings only.
- Code samples are complete enough to run or are clearly marked as fragments.

### Diagrams and tables

- Prefer SVG for diagrams. Use inline SVG with the `.noe-diagram` classes, or `currentColor`, so diagrams follow the theme.
- Stroke 1 to 1.5px; text in the body sans at 13px or more; arrows with small open heads.
- The page's accent highlights at most one element or path. Everything else is in text or muted colors.
- Number figures and tables, with captions: *Figure 1.* followed by a sentence.
- Tables are ruled, not boxed: strong rules above and below, hairlines between rows, small-capital column heads, tabular numerals.
- For data visualization, choose palettes for perceptual accuracy and color-vision deficiency first; brand colors second.

## 13. Checklist for a new page

Before publishing a Noetarium page, confirm:

- [ ] It loads `tokens.css` (and `noetarium.css` if it is documentation), vendored at a recorded commit.
- [ ] No third-party fonts, scripts, analytics or trackers are loaded.
- [ ] The name and motto are exactly as in [§8](#8-names-logos-and-artwork), with no translation or transliteration of the motto. Only the approved PNG emblems appear, unaltered.
- [ ] It reads well in both themes and in print.
- [ ] Text contrast is at least 4.5:1, and focus is visible.
- [ ] Headings are in order, images have appropriate alternative text, and Greek is marked with `lang`.
- [ ] There is at most one ornament per screen-height, and nothing animates.
- [ ] Only work with a public repository is named, and claims about it match its published description.
