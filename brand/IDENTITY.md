# Noetarium visual identity

Version 1.0.0 · Selected artwork and canonical palette system

Emblems and palettes are named here by their file and token slugs.

## 1. Identity

Five emblems share an ultramarine ground, a silver rounded-square frame, an eight-pointed guiding star, geometric symmetry, and a nearly flat Bauhaus-inspired print aesthetic. The Noetarium emblem uses a radiant horizon, crystals, and a hammer-and-anvil device; these are not mandatory motifs for the others.

Motto: **Φαντασίᾳ ζητοῦμεν**

| Emblem | Distinctive motifs |
|---|---|
| `noetarium` | Arch, radiant horizon, crystals, hammer and anvil |
| `eidonaut` | Wireframe cube, mathematical surface, perspective grid |
| `dialektikon` | Intersecting circles, convergence, faceted central star |
| `keimelion` | Cabinet of curiosities, crystal, objects and compartments |
| `mnemon` | Hourglass, nested frames, open book |

## 2. Canonical sRGB palette

| Emblem | Palette | Background | Highlight | Accent | Secondary silver |
|---|---|---|---|---|---|
| `noetarium` | Ultramarine & Silver | `#17297A` | `#DDE1E8` | `#8B99B4` | `#AFB8C4` |
| `eidonaut` | Byzantine Silver | `#17297A` | `#DDE1E8` | `#9181B8` | `#AFB8C4` |
| `dialektikon` | Ultramarine & Champagne | `#17297A` | `#DDE1E8` | `#C3A477` | `#AFB8C4` |
| `keimelion` | Glacial Silver | `#17297A` | `#DDE1E8` | `#83B8CF` | `#AFB8C4` |
| `mnemon` | Patinated Silver | `#17297A` | `#DDE1E8` | `#659F95` | `#AFB8C4` |

`palettes/palettes.json` is the canonical machine-readable token record. YAML and CSS are equivalent representations. The hex codes describe intended base colors, not measured pixel values of the approved generative raster artwork. That artwork contains subtle tonal variation. Do not sample it to redefine the tokens.

Use the highlight for text over ultramarine; reserve the accents chiefly for visual differentiation, not small body text. Check WCAG contrast for each actual foreground/background pair (4.5:1 for normal text, 3:1 for large text and relevant UI graphics). Pair color with labels or symbols rather than relying on color alone.

## 3. Artwork use and status

- `logos/original/`: five selected 1254 × 1254 PNGs, preserved byte-for-byte. Authoritative appearance.
- `logos/512/`: primary avatar and general-purpose web exports. Use `noetarium` for the organization.
- `logos/256/`: compact web and documentation exports. Scale with maintained aspect ratio.
- `logos/svg-draft/`: five actual editable path-based, four-token flat-color traces; no embedded bitmap. These are automated approximations, not hand-reconstructed vector masters. Fine outlines, joins, facets and local color assignments can differ from the originals. Review/refine before replacing any approved PNG.

Keep the complete square and native background; do not stretch, crop the core motif, add outlines, alter the star, recolor an emblem into another emblem's palette, or apply drop shadows/gloss. Provide external clear space approximately 8% of the mark width when layout permits. For circular avatar crops, preview the result and retain the original square master. Small rendered sizes may obscure fine detail; use the unmodified mark by default and request approval before creating simplified micro-marks. No wordmarks are approved.

## 4. Editorial style (proposed implementation defaults)

Aim for a subtle dark-academic aesthetic: disciplined geometry, restrained ornament, a sense of intellectual exploration, and legible documentation. Avoid excessive decorative elements, faux parchment, animations, and large decorative blocks that make content hard to scan.

For controlled web surfaces, use an ink-dark neutral page surface, silver text, ultramarine graphic fields, and local accents. Favor a classical serif for display headings (e.g. Georgia or an existing licensed serif), a legible system sans-serif for prose, and a system monospace for code. Use generous spacing and thin dividers. Keep native GitHub theme behavior for GitHub Markdown, where custom stylesheets and custom typography are not reliably available. Do not introduce external fonts, tracking, or unnecessary build dependencies just for branding.

Use a shared stylesheet/design tokens on controlled sites or existing documentation systems that support them, rather than duplicating styles. The supplied `palettes/palettes.css` exposes shared tokens and `[data-brand="<slug>"]` accent overrides; `palettes/editorial.css` is an optional scoped example for a controlled page, not a GitHub README stylesheet. Adapt to an existing site's conventions. Support light/dark preferences, readable focus states, and alt text. Verify mobile and dark/light rendering.

## 5. Governance

Keep the organization repository as the canonical distribution point for these assets if the existing repository layout permits. Change artwork or palette tokens only after approval; derived exports may be regenerated from the original. Do not implicitly license the artwork under a software license; follow the owner's existing policy or ask the owner to decide. Preserve existing descriptions, license decisions, contribution/security policies, and other repository work.

GitHub profile integration: use public `.github/profile/README.md` for the organization profile, subject to the organization's configuration. The organization avatar is separately managed in organization settings; individual repositories do not have ordinary user-style profile avatars. Use emblems in README content, docs, or deliberately configured social-preview graphics, rather than claiming a repository avatar was set. See [GitHub organization profile documentation](https://docs.github.com/en/organizations/collaborating-with-groups-in-organizations/customizing-your-organizations-profile) and [GitHub Markdown documentation](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax).
