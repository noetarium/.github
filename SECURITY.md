# Security policy

This is the default security policy for repositories in the Noetarium organization. **If a repository has its own `SECURITY.md`, follow that file instead.** It takes precedence over this one.

There is no organization-wide supported release line, response-time commitment or bug bounty.

## Reporting a vulnerability

Please **do not report security vulnerabilities in public issues, discussions, pull requests or commit messages.** Public disclosure before a fix is available can put users at risk.

1. **Use GitHub private vulnerability reporting where it is available.** Open the affected repository's **Security** tab. If you see **Report a vulnerability**, use it. The report is visible only to you and the repository's maintainers. See [GitHub's instructions](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability).
2. **Use a private channel the repository publishes,** if its own documentation names one.
3. **If neither is available,** or you cannot access the affected repository, report privately through the organization's public `.github` repository: [report a vulnerability in noetarium/.github](https://github.com/noetarium/.github/security/advisories/new). Name the affected repository and component in the report.
4. **As a last resort,** if none of the above works, open an issue in [noetarium/.github](https://github.com/noetarium/.github/issues) that says only that you have a security report and would like a private way to send it. **Include no details** of the vulnerability, the affected component or how to reproduce it. A maintainer will arrange a private channel.

> [!NOTE]
> Noetarium has not yet published an organization-wide security contact such as an email address. This section will be updated if one is established.

## What to include

Where it is safe to share, a useful report includes:

- the affected repository and the branch, commit, tag or release;
- a description of the issue and the conditions needed to trigger it;
- the likely impact;
- steps to reproduce, or a minimal proof of concept;
- any suggested mitigation.

Do not include real credentials, private keys, access tokens, personal data or unrelated confidential material. If a secret has been exposed, say so and say where, without repeating it.

## Supported versions

Supported versions, if any, are defined by each repository. Where a repository does not define them, identify the exact commit or release you tested, and assume that only the latest state of the default branch may receive fixes.

## Coordinated disclosure

Noetarium favors coordinated disclosure:

- Please keep the report private while maintainers evaluate it and prepare a fix.
- Maintainers will aim to acknowledge reports, keep reporters informed, and agree on a disclosure time. No specific response time is promised.
- When the issue is fixed, maintainers may publish a GitHub security advisory. Reporters are credited if they wish to be.

## Scope

This policy covers code, configuration, documentation and published artifacts in repositories owned by the `noetarium` organization. Vulnerabilities in third-party dependencies should also be reported to their upstream maintainers.
