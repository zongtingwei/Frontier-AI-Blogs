---
article_id: 252f9e34d1be6f147f37
source_content_hash: f7cc0dc35f7bcf8f9c0ef9d298013ca4ef741f4a7ae75fe094f4333332b6d70c
source_summary_hash: 2b7e8ae8a6232c36ebfe076a805c9686af10de8dd065b6bbe29aaed572c52109
generated_at: '2026-12-04T12:16:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Code now reads `AGENTS.md` instead. If your team
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:34+00:00'
  input_hash: 550bc7527269f3bf259a8337e2f4c819221c3574aeb6c2b5efd8b03e5b53be47
---

# Claude Code Reads AGENTS.md When CLAUDE.md Is Absent

In a project without `CLAUDE.md`, Claude Code read `AGENTS.md` instead. Teams maintaining one instructions file for several coding tools no longer needed a second copy, and no setup was required when someone opened the project for the first time.

## Practical use

This supports reuse of project instructions across coding tools, and the behavior could be changed under Project instructions in `/config`.

## Evidence and limitations

It required Claude Code 2.1.277 or later, or 2.1.281 or later in some setups, such as on Amazon Bedrock or with telemetry disabled.

[Source](https://claude.com/changelog/claude-code-reads-agents-md)
