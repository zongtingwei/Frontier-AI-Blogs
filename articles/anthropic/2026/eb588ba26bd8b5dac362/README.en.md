# Claude Security Plugin Adds Findings Triage

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-24

The blog says the Claude Security plugin for Claude Code can take findings from existing scanners as a SARIF file, check each one, and return those it judges valid in fix order. It can also analyze a repository's attack surface and review pull requests in GitHub Actions. Pull request review requires a GitHub-hosted Linux runner on GitHub.com and Claude API access or a third-party provider; it cannot sign in with a Claude subscription. The plugin runs on a paid plan, the Claude API, Amazon Bedrock, Google Cloud's Agent Platform, or Microsoft Foundry, and Pro users must enable dynamic workflows in `/config` first.

## Practical use

It can organize existing scan results, assess attack surfaces, and assist with pull request security checks. Install it in Claude Code with `/plugin install claude-security@claude-plugins-official`, and add the workflow file to the repository for pull request review.

## Evidence and limitations

Check rejected findings and use only lists from trusted sources. Enable pull request review only where everyone who can push is trusted, because pull request text or code can steer the scan, cause code execution, and use the job's credential; results in a public repository can disclose a live vulnerability. By default, jobs fail for pull requests from forks. With the sample workflow, Dependabot pull requests pass without scanning, as do draft pull requests from repository branches until marked ready. Users must review and apply patches themselves. Triage and attack-surface analysis count toward usage, while pull request review counts against the account owning the job credential.

[Source](https://claude.com/changelog/claude-security-plugin-triages-findings)
