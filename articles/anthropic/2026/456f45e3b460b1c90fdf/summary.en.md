---
article_id: 456f45e3b460b1c90fdf
source_content_hash: 8f394c6812cc532469af189c3cea86a2e2d8937a1792bf610ddd269e900403a7
source_summary_hash: 68e2db3c464cf93fd50850cc8322fc6765a9da587f5641ee5a9052e912c7d34a
generated_at: '2026-12-13T12:41:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: find more than ten thousand high- or critical-severity vulnerabilities
  across the most systemically important software
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:10+00:00'
  input_hash: a5a6b7def0d28d46ec6c158db7f32b45255f6e7e473cac192a1d09e785bf5c1f
---

# Project Glasswing: An initial update

One month into Project Glasswing, roughly 50 partners using Claude Mythos Preview found over 10,000 high- or critical-severity vulnerabilities in systemically important software, with several partners reporting 10x-plus faster vulnerability discovery; Cloudflare alone reported 2,000 vulnerabilities (400 high or critical). Anthropic also scanned 1,000+ open-source projects, where Mythos Preview estimated 6,202 high- or critical-severity findings, of which 1,752 were assessed by six independent security research firms—90.6% were confirmed real and 62.4% confirmed high or critical. The blog says the bottleneck has shifted from finding vulnerabilities to human validation, disclosure, and patching, and offers hardening advice for developers and network defenders.

## Practical use

Provides real-world scale and validated-accuracy figures for AI-assisted vulnerability discovery, details on coordinated disclosure, and concrete official recommendations (shorter patch cycles, stronger defaults, MFA), plus the status of the Claude Security beta, Cyber Verification Program, and open-source scanning tools.

## Evidence and limitations

All data is self-reported by Anthropic and partners (Cloudflare, Mozilla, Oracle, etc.), with some counts relying on Claude's own severity assessments; most findings are still within the 90-day disclosure window with few patches (only 75 of 530 high/critical patched). Mythos Preview is not publicly released, so third-party benchmark results cannot be independently verified, and the defensive advice is general guidance, not a guarantee of security for specific systems.

[Source](https://www.anthropic.com/news/glasswing-initial-update)
