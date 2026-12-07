# noetarium/.github

This repository holds Noetarium's organization-level GitHub configuration: the public organization profile, default community health files, and the shared visual identity resources.

Other work lives in its own repositories, under their own policies.

## Contents

| Path | Purpose | Applies to |
| --- | --- | --- |
| [`profile/README.md`](profile/README.md) | Public organization profile shown at [github.com/noetarium](https://github.com/noetarium) | Organization profile page |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | General contribution guidance | Default for organization repositories |
| [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) | Contributor Covenant 3.0, adapted | Default for organization repositories |
| [`SECURITY.md`](SECURITY.md) | How to report vulnerabilities privately | Default for organization repositories |
| [`SUPPORT.md`](SUPPORT.md) | Where to ask for help | Default for organization repositories |
| [`.github/ISSUE_TEMPLATE/`](.github/ISSUE_TEMPLATE/) | Bug report and feature request issue forms, plus `config.yml` | Default for organization repositories |
| [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) | Default pull request description | Default for organization repositories |
| [`brand/`](brand/) | The approved visual identity (emblems, canonical palette), design guidelines, design tokens, an opt-in stylesheet and a local demonstrator | Canonical source for the identity; nothing is applied automatically |

## How organization defaults work

GitHub uses the supported community health files in this public repository as defaults for any repository owned by `noetarium` that does not provide its own. This happens regardless of the destination repository's visibility. The defaults are displayed and linked by GitHub; they are not copied into other repositories and are not included in clones or downloads of them. See [Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file).

**A repository's own file always wins.** For a given file, GitHub looks in the repository's `.github/` folder, then its root, then its `docs/` folder, and only falls back to this repository when none exists.

**Issue templates do not merge.** If a repository has *any* file in its own `.github/ISSUE_TEMPLATE/` folder, including only a `config.yml`, none of the default issue templates or default `config.yml` from this repository are used for it. A repository that wants these forms plus its own must copy them.

Things this repository **cannot** provide as defaults:

- **Licenses.** GitHub does not support a default `LICENSE`. Each repository chooses and records its own license.
- **`CODEOWNERS`, workflows, branch protection, rulesets and security settings.** These are configured in each repository or in organization settings. Files here describe policy; they do not enforce it.
- **Styling of GitHub pages.** The stylesheets in `brand/styles/` are not applied to the organization profile, READMEs or any other page GitHub renders.

## Public profile versus repository configuration

`profile/README.md` is the only file here that GitHub displays on the organization's public profile page. Everything else is either a community default (the root Markdown files and `.github/`) or reference material (`brand/`). This README itself is shown only when someone opens this repository.

A member-only profile would live in a separate private `.github-private` repository. None exists at present.

## What stays repository-specific

Each repository decides for itself, and records:

- its license;
- its maintainers and code owners;
- its technology stack, coding standards, branching model and release process;
- its supported versions and security response details;
- whether, and how, it accepts outside contributions;
- its own specifications and architectural decisions, which take precedence over the general guidance here.

## Visual identity

Noetarium's visual identity and shared visual resources live in [`brand/`](brand/README.md):

- [`brand/IDENTITY.md`](brand/IDENTITY.md) is the approved identity v1.0.0 guide. The emblems are in [`brand/assets/logos/`](brand/assets/logos/): the PNGs in `original/` are the approved masters, and the SVGs in `svg-draft/` are unapproved drafts.
- [`brand/palettes/palettes.json`](brand/palettes/palettes.json) is the canonical color palette, also available as YAML and CSS.
- [`brand/DESIGN_GUIDELINES.md`](brand/DESIGN_GUIDELINES.md) is the reference for the visual language, including which decisions are approved and which are provisional.
- [`brand/styles/tokens.css`](brand/styles/tokens.css) defines framework-independent CSS custom properties for color, type, spacing and focus, with dark and light themes.
- [`brand/styles/noetarium.css`](brand/styles/noetarium.css) is an opt-in documentation stylesheet built on those tokens.
- [`brand/demo/index.html`](brand/demo/index.html) is a local, static demonstrator of both themes.

The stylesheets are intended for pages Noetarium renders itself, such as a future documentation site, a static site generator theme or another website. They work in any environment that loads ordinary CSS. They have no effect on pages that GitHub renders.

Other repositories can link an emblem at a pinned commit in their README. Future sites adopt the stylesheets by copying or vendoring `palettes.css` and the two stylesheets at a recorded commit, or by referencing them from a build step. See [`brand/README.md`](brand/README.md#adopting-the-stylesheets).

## Proposing changes

1. Open an issue in this repository describing the change and why it is needed, or open a pull request directly for small corrections.
2. Keep each pull request focused on one concern.
3. Changes to a default file affect every repository that does not override it, so describe the expected effect in the pull request.
4. Changes to the organization profile or visual identity should include a preview in both light and dark themes.

## Open decisions

Several organizational choices are deliberately left open rather than guessed. They are listed in [`brand/README.md`](brand/README.md#open-decisions) (visual identity) and in the relevant files: the private conduct-reporting channel ([`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md#reporting-an-issue)), the security contact ([`SECURITY.md`](SECURITY.md)), and licensing of the organization's documentation and design resources ([`brand/README.md`](brand/README.md#licensing)).
