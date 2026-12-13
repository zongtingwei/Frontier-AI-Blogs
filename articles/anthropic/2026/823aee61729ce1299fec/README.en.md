# Measuring LLMs' impact on N-day exploits

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-08

Anthropic tested whether large language models can rapidly develop N-day exploits from public patches. On 18 Firefox SpiderMonkey security patches, Claude Mythos Preview autonomously built 8 working code-execution exploits, with the first PoC appearing in about 12 minutes. On 21 Windows kernel local privilege escalation vulnerabilities (binary-only), it produced 18 PoCs and 8 complete escalation chains from low-privilege user to SYSTEM, at an average of about $2,000 in API costs per escalation; the blog notes patch weaponization has shrunk from weeks to hours and urges defenders to speed up patch deployment.

## Practical use

Useful for understanding quantitative methods for assessing LLM-driven patch-gap threats, including the Firefox jsshell and Windows kernel evaluation frameworks, criteria for PoCs versus full exploit chains, and supply-side mitigations such as memory-safe languages and Control Flow Guard.

## Evidence and limitations

Results come from Anthropic's own evaluation environments (jsshell and controlled VMs with no network access, verified via crashes and whoami escalation) and cover only specific patch samples; the blog states turning exploits into real attack operations still requires target discovery, delivery, and evasion work. Firefox bugs were limited to those publicly patched for at least 90 days, and the Windows tests covered only local privilege escalation, not remote exploitation.

[Source](https://www.anthropic.com/research/n-days)
