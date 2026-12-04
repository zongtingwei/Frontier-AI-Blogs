---
article_id: 046b792fcbb07365e7ae
source_content_hash: 85635a2ebd81edf2170b0770aaa9935031ab351d60abc9fdfcbb1f1434ae99f7
source_summary_hash: a86c2ff18e74e0b0beab1b40ddd340b834d416a631dab86433ef8f4c55ca6ed2
generated_at: '2026-12-04T12:16:58+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: a session that reaches it pauses with the `budget_reached` stop reason
  instead of starting new model requests
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:58+00:00'
  input_hash: d489e0bfe18fffe130cb54dc0de466afcd56fd55caf0cf20e4ef7be5348dfbbe
---

# Claude Managed Agents Adds Session Spending Limits

The announcement says a Claude Managed Agents session can have a hard spending budget calculated at list rates. When it is reached, the session pauses with the `budget_reached` stop reason instead of starting new model requests. A session can also have an advisor model at least as capable as the agent's own model, consulted by the primary thread during moments such as planning or final review; consultations are billed at the advisor's rates. The `inference_geo` setting selects where inference runs per agent or per session, and skills in a mounted repository's `.claude/skills` folder are discovered when the session starts.

## Practical use

These controls can limit budget exposure for long-running sessions, add advisor review at key stages, and manage inference location and repository-based skill configuration.

## Evidence and limitations

The announcement does not specify pause latency, supported regions, or how advisor capability is determined. The budget uses list rates and advisor consultations are billed separately, so the cap should not be interpreted as a single ceiling on every related cost.

[Source](https://claude.com/changelog/managed-agents-session-spend-limits)
