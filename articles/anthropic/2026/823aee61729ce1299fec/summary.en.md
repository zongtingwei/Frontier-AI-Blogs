---
article_id: 823aee61729ce1299fec
source_content_hash: 181daf401237697b57e1412140d5238a9e6ba136f5b14191148df01fac148109
source_summary_hash: 59075d990af2dd8c810a2c81b6fbcb51ae2007f8c67678fa9021d08078cd6fdf
generated_at: '2026-12-13T12:41:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across 18 recent Firefox security patches, Claude Mythos Preview, our
  most capable model, built 8 working code-execution exploits autonomously.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: ccfefc408f8f93b666cd7da1f69c11acf3524f9dc72d58bc86ef39d783161526
---

# Measuring LLMs' impact on N-day exploits

Anthropic tested whether large language models can rapidly develop N-day exploits from public patches. On 18 Firefox SpiderMonkey security patches, Claude Mythos Preview autonomously built 8 working code-execution exploits, with the first PoC appearing in about 12 minutes. On 21 Windows kernel local privilege escalation vulnerabilities (binary-only), it produced 18 PoCs and 8 complete escalation chains from low-privilege user to SYSTEM, at an average of about $2,000 in API costs per escalation; the blog notes patch weaponization has shrunk from weeks to hours and urges defenders to speed up patch deployment.

## Practical use

Useful for understanding quantitative methods for assessing LLM-driven patch-gap threats, including the Firefox jsshell and Windows kernel evaluation frameworks, criteria for PoCs versus full exploit chains, and supply-side mitigations such as memory-safe languages and Control Flow Guard.

## Evidence and limitations

Results come from Anthropic's own evaluation environments (jsshell and controlled VMs with no network access, verified via crashes and whoami escalation) and cover only specific patch samples; the blog states turning exploits into real attack operations still requires target discovery, delivery, and evasion work. Firefox bugs were limited to those publicly patched for at least 90 days, and the Windows tests covered only local privilege escalation, not remote exploitation.

[Source](https://www.anthropic.com/research/n-days)
