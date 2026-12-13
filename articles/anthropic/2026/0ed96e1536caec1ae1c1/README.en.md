# Claude Code in the Cloud: A Field Guide to Cloud Sessions

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-06

The post explains Claude Code cloud sessions: each task runs in an isolated VM with the repository cloned onto a new branch, differing from local sessions in isolation, parallelism, and credential scope. The author ran four real sessions on a Node example repo, with three parallel sessions finishing in 87 seconds (fixing a race-condition-related flaky test, rewriting outdated API docs, and rewriting a JSON logger), and covers typical workflows, common GitHub dual-permission configuration failures, and environment setup and security practices.

## Practical use

Helps decide which tasks suit cloud sessions (parallel small fixes, repeated test reruns for evidence, PR auto-fixes, scheduled tasks), how to write self-contained task prompts with verification commands using claude --cloud, and how to troubleshoot GitHub App installation, SAML/SSO, and IP allowlist issues.

## Evidence and limitations

Demo figures come from the author's small self-built example repo (with simulated repo recreation steps) on VMs of roughly 4 vCPU/16GB RAM/30GB disk; availability and timing reflect the product state at publication. Personal ~/.claude configs are not synced to the cloud, and Zero Data Retention organizations cannot use cloud sessions.

[Source](https://claude.dev/blog/claude-code-in-the-cloud)
