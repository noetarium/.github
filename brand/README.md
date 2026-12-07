# Noetarium brand resources

This directory is the canonical home of Noetarium's visual identity. It holds the approved emblems, the canonical color palette, the design guidelines, CSS design tokens, an opt-in documentation stylesheet, and a local demonstrator.

`brand/` is a Noetarium convention, not a directory GitHub treats specially.

> [!IMPORTANT]
> **Placing CSS here does not style anything on GitHub.** The organization profile, READMEs, issues and other pages rendered by GitHub ignore custom CSS and fonts. These stylesheets take effect only on pages Noetarium renders itself and that load them explicitly. No such site exists yet, so for now they are reusable assets only.

## Contents

| Path | What it is | Status |
| --- | --- | --- |
| [`IDENTITY.md`](IDENTITY.md) | Identity v1.0.0 brand guide: emblem use, palette, governance | **Approved** (editorially adapted) |
| [`assets/logos/original/`](assets/logos/original/) | The five selected emblems, 1254 × 1254 PNG | **Approved masters**, byte-for-byte |
| [`assets/logos/512/`](assets/logos/512/), [`assets/logos/256/`](assets/logos/256/) | Resized PNG exports of the masters | **Approved** exports for everyday use |
| [`assets/logos/svg-draft/`](assets/logos/svg-draft/) | Automated flat-color vector traces | **Draft**: not approved, do not substitute |
| [`palettes/`](palettes/) | Canonical palette: `palettes.json` (normative), `palettes.yaml`, `palettes.css`; `editorial.css` example | **Approved** colors; `editorial.css` is an optional example |
| [`SHA256SUMS`](SHA256SUMS) | Checksums of every imported identity file | Integrity record |
| [`DESIGN_GUIDELINES.md`](DESIGN_GUIDELINES.md) | How to apply the identity: color roles, type, layout, accessibility | Mixed: approved items marked |
| [`styles/tokens.css`](styles/tokens.css) | Semantic CSS custom properties built on the canonical palette; dark and light themes | Brand colors approved; functional tokens proposed |
| [`styles/noetarium.css`](styles/noetarium.css) | Opt-in stylesheet for documentation pages | Proposed |
| [`assets/ornaments/`](assets/ornaments/) | Divider SVGs in dark and light variants | Proposed decoration, not emblems |
| [`tools/check-tokens.py`](tools/check-tokens.py) | Checks that palette values agree across JSON, YAML and CSS | Maintenance |
| [`demo/index.html`](demo/index.html) | Static demonstrator of the emblems, tokens and stylesheet in both themes | For local preview only |

## The identity, v1.0.0

The approved identity is recorded in [`IDENTITY.md`](IDENTITY.md), adapted from the identity package's guide to follow this repository's editorial rules; the colors, artwork rules and governance are unchanged. Paths it mentions, such as `logos/original/`, are relative to that package. In this repository they live under `brand/assets/`, and `palettes/` is `brand/palettes/`.

| Palette | Accent | Emblem (256 px) |
| --- | --- | --- |
| Ultramarine & Silver | `#8B99B4` | [`noetarium.png`](assets/logos/256/noetarium.png) |
| Byzantine Silver | `#9181B8` | [`eidonaut.png`](assets/logos/256/eidonaut.png) |
| Ultramarine & Champagne | `#C3A477` | [`dialektikon.png`](assets/logos/256/dialektikon.png) |
| Glacial Silver | `#83B8CF` | [`keimelion.png`](assets/logos/256/keimelion.png) |
| Patinated Silver | `#659F95` | [`mnemon.png`](assets/logos/256/mnemon.png) |

All five share the ultramarine background `#17297A`, the highlight `#DDE1E8` and the secondary silver `#AFB8C4`. File names, palette keys and `data-brand` slugs are stable identifiers.

### Approved, derived and draft artwork

- **Masters:** `assets/logos/original/*.png` define the approved appearance. They are stored exactly as delivered; [`SHA256SUMS`](SHA256SUMS) records their hashes. Never edit, re-encode or optimize them in place.
- **Exports:** `512/` and `256/` are resized from the masters. Use them for presentation: 512 for avatars and large web use, 256 for compact use. New sizes may be derived from the masters.
- **Drafts:** `svg-draft/*.svg` are automated path traces with no embedded raster. Outlines, joins and colors can differ from the masters. They are not approved vector masters: do not use them in place of the PNGs without the owner's approval.

The canonical hex values describe the intended colors. The PNGs have tonal variation, so do not sample them to redefine colors.

### Provenance

Imported from the identity v1.0.0 package on 2026-12-06. All imported files matched the package's own checksums before import. `IDENTITY.md` has since been edited, so its checksum in `SHA256SUMS` is this repository's, not the package's. To verify the files here, run this from `brand/`:

```sh
grep -v '^#' SHA256SUMS | sha256sum -c
```

### Organization avatar

The organization avatar is set in GitHub's organization settings, not by a file in this repository. The prepared image is [`assets/logos/512/noetarium.png`](assets/logos/512/noetarium.png). An organization owner sets it at **github.com/organizations/noetarium/settings/profile** under **Profile picture → Upload a new picture**, choosing that file and keeping the full square in the crop. GitHub shows avatars with rounded corners, which suits the emblem's rounded frame. Repositories have no avatar of their own; an emblem can appear in a repository's README instead.

## Reusing the identity in other repositories

- **Emblems in another README:** link the PNG export at a fixed commit or tag of this repository, for example `https://raw.githubusercontent.com/noetarium/.github/<commit>/brand/assets/logos/256/<slug>.png`. A pinned link keeps working, and does not change unexpectedly, if files here move or are revised. Alternatively, copy the export into the other repository, keep its file name, and note its source commit.
- **Colors:** read `palettes/palettes.json`, or vendor `palettes/palettes.css`. Do not retype hex values.
- **Self-rendered pages:** follow [Adopting the stylesheets](#adopting-the-stylesheets) and set `data-brand` to the slug of the palette in use.

## Adopting the stylesheets

The CSS is plain, framework-independent and needs no build step or JavaScript.

1. **Copy or vendor** `palettes/palettes.css`, `styles/tokens.css` and, if wanted, `styles/noetarium.css` into the site, and record the commit of this repository they came from. Do not hot-link them from `raw.githubusercontent.com`: it is not a CDN, and a change here would silently change the site.
2. **Load them in this order:**

   ```html
   <link rel="stylesheet" href="/css/palettes.css">
   <link rel="stylesheet" href="/css/tokens.css">
   <link rel="stylesheet" href="/css/noetarium.css">
   ```

   To use another accent, set `data-brand` to its palette slug, for example `<html data-brand="<slug>">`.

3. **Opt in with classes.** Put `class="noe-page"` on `<body>` and wrap long-form content in `class="noe-prose"`. Nothing else is styled.
4. **Fonts (optional).** The named fonts are not bundled. To use them, self-host the OFL-licensed files and declare them with `@font-face` before loading the tokens. See [Typography](DESIGN_GUIDELINES.md#5-typography). Without them, the system fallbacks apply.
5. **Themes.** Pages follow the reader's system preference. Set `data-theme="dark"` or `data-theme="light"` on `<html>` to force one.
6. **Frameworks.** In a static site generator or component framework, import the same files into its global styles. Map its own theme variables to the `--noe-*` tokens rather than copying hex values.

To preview locally, open [`demo/index.html`](demo/index.html) in a browser straight from a clone. Add `?theme=dark` or `?theme=light` to the URL to force a theme.

## Contributing to the design system

- Propose changes by issue or pull request in this repository.
- Distinguish clearly between corrections, provisional additions and changes to established identity. Changes to established identity need explicit approval from the organization's owners.
- Include before-and-after previews in both themes, and contrast figures for any color change.
- Update `DESIGN_GUIDELINES.md`, `tokens.css` and the demonstrator together, so they do not drift apart.
- **Artwork and palette values change only with the owner's approval.** Change `palettes/palettes.json` first, then the YAML and CSS, and run `python3 brand/tools/check-tokens.py`.
- `palettes/editorial.css` is the package's optional example stylesheet, kept as delivered. The maintained stylesheet is `styles/noetarium.css`.

## Licensing

No license has yet been chosen for the contents of this directory. The identity package assigns no artwork license. Until the owner decides, the emblems, stylesheets, ornaments and guidelines are published for use within Noetarium, and no general reuse license is granted. See the [open decisions](#open-decisions) below.

The CSS refers to typefaces by name only; it contains no font files. The suggested fonts (EB Garamond, Source Sans 3 and IBM Plex Mono) are distributed by their authors under the SIL Open Font License 1.1, which permits self-hosting and redistribution with the license text and without selling the fonts alone. Note the reserved font names: "Source" (Adobe) and "Plex" (IBM). Modified versions, including subsets, may need renaming.

Any software license chosen for a repository does not grant permission to use Noetarium's names, motto or artwork as trademarks.

## Open decisions

These need a decision from the organization's owners:

1. **Functional tokens and typefaces.** Approve or revise the proposed text, link, surface and state colors and the typefaces in `tokens.css`. The brand colors are already approved.
2. **Vector masters.** Whether to commission hand-refined SVGs. The current SVGs are drafts and must not replace the PNG masters until approved.
3. **Micro-marks.** Whether simplified marks are wanted for very small sizes. The identity guide asks for approval before creating any.
4. **Licensing.** Licenses for the artwork, the CSS and the documentation, with trademark use of names and emblems excluded. (`CODE_OF_CONDUCT.md` is already CC BY-SA 4.0, inherited from Contributor Covenant.)
5. **Font hosting.** Whether websites should self-host the suggested fonts, and whether a shared, subset font package should be kept here.
6. **Canonical home.** If a dedicated design-system repository or documentation site is created later, move these resources there and leave a pointer here, so there is one source of truth.
