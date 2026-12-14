---
article_id: e4bdeb479512926e1731
source_content_hash: 6fb472e43ddfed906ee45079099be7b8e00263ce4d6d8199efdcc322e14b166d
source_summary_hash: bf0f2e1308a14d3abe7f1c85c33ac97b9b55dcd5e0ecb45ecaac43fd08e8322b
generated_at: '2026-12-14T12:42:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Rather than supervising what the agent does, we supervise what it’s
  *able* to do by enforcing access boundaries
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:18+00:00'
  input_hash: 22508f3ee0e11f7fcdd5222f15bf567a1b0374f186b386d79300596504e42b7f
---

# How we contain Claude across products

Anthropic's blog describes its containment architectures for limiting the "blast radius" of its agent across three products: claude.ai uses temporary server-side sandboxes isolated with gVisor containers; Claude Code combines human-in-the-loop approvals with OS-level sandboxing, reducing permission prompts by 84%; Claude Cowork uses local VM isolation with files mounted in read-only, read-write, or non-deletable modes. The post reviews several security incidents: hooks that executed before the trust dialog, direct prompt injection via employee user identities (24 of 25 retry attempts succeeded in exfiltrating data), exfiltration via the api.anthropic.com allowlist, and how VM isolation prevented EDR tools from observing activity.

## Practical use

Offers concrete engineering patterns and lessons for building security boundaries in AI agent systems: prefer hard environment-level boundaries over probabilistic model-level defenses; match isolation strength to user technical ability; and note that self-built components (like allowlist proxies) are more prone to flaws than mature infrastructure. It also discusses forward-looking risks such as persistent memory poisoning, multi-agent trust escalation, and agent identity.

## Evidence and limitations

It is Anthropic's own account, based on its specific products and some internal red-team and telemetry data (e.g., a 93% approval rate, 24/25 exfiltration success), without independent third-party verification. Some metrics (such as Claude Opus 4.7's injection success rate on the Gray Swan benchmark) are vendor-reported, and the security architecture descriptions reflect only the state at the time of writing, with no guarantee of continued applicability.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
