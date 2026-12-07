# Contributing

This is the default contribution guide for repositories in the organization. **If a repository has its own `CONTRIBUTING.md`, follow that file.** It takes precedence over this one, as do the repository's specifications, architectural decisions and coding standards.

Not every repository is open to outside contributions. Check the repository's README before investing effort.

## 1. Find the right repository

Issues and pull requests belong in the repository they concern. Each repository has its own maintainers and conventions.

Questions about the organization profile, these default files or the shared design resources belong in [noetarium/.github](https://github.com/noetarium/.github).

## 2. Look before you write

- Read the project's README and any documentation it links to.
- Search existing issues and pull requests, open and closed.
- If the project keeps a list of open questions or design decisions, read the relevant entries.

## 3. Reporting bugs and proposing features

Use the issue forms where the repository offers them.

- **Bugs:** say what you did, what you expected, and what happened instead. Include the version or commit and only the environment details that matter.
- **Features:** describe the problem or motivation first, then the behavior you propose. Maintainers may solve the underlying problem differently.

## 4. Discuss substantial changes first

Open an issue before starting work that would:

- change architecture, data formats, public interfaces or specified behavior;
- add a dependency or a new tool to the build;
- span many files or take more than a few hours to review.

A short discussion is cheaper than a rejected pull request. Small fixes, such as typos, broken links or obvious bugs, can go straight to a pull request.

## 5. Making changes

- **Branches and forks:** if you do not have write access, fork the repository and work on a branch in your fork. If you do, work on a branch in the repository. Follow the repository's branching model if it documents one.
- **Focus:** keep each pull request to one concern. Separate refactoring from behavior changes.
- **Respect existing decisions:** follow the repository's documented architecture, specifications and conventions. If you think one is wrong, raise it as an issue rather than working around it.
- **Keep status explicit:** explain terms before relying on them, distinguish evidence from interpretation, and do not present exploratory ideas as settled decisions.
- **Commit messages:** write messages that explain why a change was made. Follow the repository's convention if it has one.

## 6. Validation and documentation

Before requesting review:

- run the checks the repository provides (tests, linters, type checks, builds) and say what you ran;
- add or update tests for behavior you change, where the project has tests;
- update documentation affected by the change;
- for documentation-only changes, check rendering and links. Code tests are not needed.

## 7. Pull requests

Use the pull request template. A good description says what changed, why, how it was validated, and what reviewers should look at closely. Link the related issue.

Maintainers may ask for changes, suggest a different approach, or decline a contribution that does not fit the project's direction. Reviews are about the work, not the person.

## 8. AI-assisted contributions

AI-assisted contributions are welcome in principle. If you use AI tools:

- **You are responsible for the contribution.** Review, understand and test everything you submit, as you would code you wrote yourself.
- **Check correctness and provenance.** Do not submit generated material you cannot explain, or material that may reproduce third-party code or text under incompatible terms.
- **Say so when it matters.** Mention substantial AI assistance in the pull request description, especially for generated code, tests or documentation. A repository may set a more specific policy.
- **Keep secrets out of prompts.** Do not paste private data, credentials or undisclosed vulnerabilities into third-party AI services.

## 9. Security

Do not report vulnerabilities in public issues or pull requests. Follow [SECURITY.md](https://github.com/noetarium/.github/blob/main/SECURITY.md).

Never commit credentials, tokens, private keys or personal data. If you commit one by mistake, tell the maintainers privately so it can be revoked. Removing it from the branch is not enough.

## 10. Public-facing organizational content

Changes to Noetarium's organization profile, websites, documentation sites or other public material should follow the [design guidelines](https://github.com/noetarium/.github/blob/main/brand/DESIGN_GUIDELINES.md). In particular:

- name only projects that have a public repository;
- show the motto in Greek only, without translation or transliteration;
- do not create or modify logos or emblems without approval;
- include light- and dark-theme previews for visual changes;
- check contrast, alternative text and keyboard access.

Application interfaces are not required to follow the organizational aesthetic where it would impair their function.

## 11. Licensing

Each repository has its own license, or none yet. Contributions are accepted under the license of the repository you contribute to. Do not contribute material you do not have the right to license that way. Using Noetarium's names or artwork is not granted by a software license.

## 12. Conduct

Participation is governed by the [Code of Conduct](https://github.com/noetarium/.github/blob/main/CODE_OF_CONDUCT.md) or the repository's own.
