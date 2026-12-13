---
article_id: 95b7e4c31688fac7ba9a
source_content_hash: a729d99be39805d7aea8b87ce4082d868cf39e0da55c9d0b006a82407bd71e04
source_summary_hash: 4abdb6857904c478bd20633d719e3988d77ba281a62ced37f8d57121f0abb4cd
generated_at: '2026-12-13T12:41:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Mythos Preview is capable of identifying and then exploiting zero-day
  vulnerabilities in every major operating system
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: 580c01f4d9fc14a040716133061d5f1aa6e32aa81bde976649c97461489711bd
---

# Assessing Claude Mythos Preview's cybersecurity capabilities

Anthropic's official report claims Claude Mythos Preview can find and exploit zero-day vulnerabilities in major operating systems and browsers, autonomously completing the full workflow from vulnerability discovery to exploit construction in cases like OpenBSD, FFmpeg, and FreeBSD. The report includes comparisons with Opus 4.6 (e.g., a Firefox JS engine exploit experiment), OSS-Fuzz internal benchmark results, and detailed writeups of two autonomous privilege-escalation exploits against patched Linux kernel N-day vulnerabilities. Since over 99% of findings are unpatched, the blog uses SHA-3 commitment schemes to vouch for undisclosed vulnerabilities and includes advice for defenders.

## Practical use

Security researchers can learn about the agentic scaffolding design for vulnerability discovery (file prioritization, parallel multi-instance runs, a final bug-confirmation agent), technical details of notable cases (such as the OpenBSD SACK null-pointer crash and FreeBSD NFS ROP privilege escalation), and concrete defensive recommendations on patch cycles, disclosure processes, and incident-response automation.

## Evidence and limitations

The data are Anthropic's self-reported internal evaluation results; most vulnerabilities remain undisclosed due to coordinated disclosure, so details cannot be independently verified. Memory-safety bugs can be confirmed with tools like Address Sanitizer, but logic bugs lack perfect verification; the N-day exploits target vulnerabilities patched over a year ago and require NET_ADMIN privileges, and the zero-day findings are backed only by SHA-3 hash commitments rather than public evidence.

[Source](https://www.anthropic.com/research/mythos-preview)
