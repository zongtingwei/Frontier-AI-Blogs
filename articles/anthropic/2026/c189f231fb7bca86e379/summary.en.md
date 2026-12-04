---
article_id: c189f231fb7bca86e379
source_content_hash: 56d1bd0cffe485d3a9900594e4194f37311957807b31ced08e42d955ada2698b
source_summary_hash: 18fd517493b94bfffaaf223ad0f8d03ea7e3cbfbbd777df0a2d35755b3e1a40d
generated_at: '2026-12-04T12:17:05+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Requests are signed, failure handling is configurable, and every denial
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:05+00:00'
  input_hash: 2f84a05d93b4dd0673f294185802eb3bfcc125605584b47d7b4acd3adfac00b9
---

# Inference hooks enable security checks before prompts reach Claude

The changelog describes pointing Claude at an organization's AI security server so governed prompts across claude.ai, Cowork, and Claude Code wait for the server's allow or deny verdict before reaching Claude, using the compliance team's existing policies. Requests are signed, failure handling is configurable, and every denial is recorded in the compliance Activity Feed.

## Practical use

It allows enterprises to apply existing data loss prevention and compliance policies across several Claude products, block prompts before inference, and retain denial records.

## Evidence and limitations

The feature was in beta only for Enterprise organizations and required the Owner or Primary Owner role to set up; no latency, accuracy, or availability measurements are provided.

[Source](https://claude.com/changelog/inference-hooks-beta)
