---
article_id: 0ed96e1536caec1ae1c1
source_content_hash: 38a1f1e7f0409218b106c211cbbb2d0b90292175bccb3d9bba4dc03f4db90e47
source_summary_hash: 2c600d00a3aa67acf27f5b6f9eb05d550b3ee72195e20f35d72be8b4686a01d3
generated_at: '2026-12-13T12:40:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Each task gets a fresh virtual machine with your repository cloned
  onto a new branch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:11+00:00'
  input_hash: b8a10d73d9a0693809e2a5350541963449aafb2ba5e19bd8596dffbaa9699868
---

# Claude Code in the Cloud: A Field Guide to Cloud Sessions

The post explains Claude Code cloud sessions: each task runs in an isolated VM with the repository cloned onto a new branch, differing from local sessions in isolation, parallelism, and credential scope. The author ran four real sessions on a Node example repo, with three parallel sessions finishing in 87 seconds (fixing a race-condition-related flaky test, rewriting outdated API docs, and rewriting a JSON logger), and covers typical workflows, common GitHub dual-permission configuration failures, and environment setup and security practices.

## Practical use

Helps decide which tasks suit cloud sessions (parallel small fixes, repeated test reruns for evidence, PR auto-fixes, scheduled tasks), how to write self-contained task prompts with verification commands using claude --cloud, and how to troubleshoot GitHub App installation, SAML/SSO, and IP allowlist issues.

## Evidence and limitations

Demo figures come from the author's small self-built example repo (with simulated repo recreation steps) on VMs of roughly 4 vCPU/16GB RAM/30GB disk; availability and timing reflect the product state at publication. Personal ~/.claude configs are not synced to the cloud, and Zero Data Retention organizations cannot use cloud sessions.

[Source](https://claude.dev/blog/claude-code-in-the-cloud)
