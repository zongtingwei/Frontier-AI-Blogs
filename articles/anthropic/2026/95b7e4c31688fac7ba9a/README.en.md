# Assessing Claude Mythos Preview's cybersecurity capabilities

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-07

Anthropic's official report claims Claude Mythos Preview can find and exploit zero-day vulnerabilities in major operating systems and browsers, autonomously completing the full workflow from vulnerability discovery to exploit construction in cases like OpenBSD, FFmpeg, and FreeBSD. The report includes comparisons with Opus 4.6 (e.g., a Firefox JS engine exploit experiment), OSS-Fuzz internal benchmark results, and detailed writeups of two autonomous privilege-escalation exploits against patched Linux kernel N-day vulnerabilities. Since over 99% of findings are unpatched, the blog uses SHA-3 commitment schemes to vouch for undisclosed vulnerabilities and includes advice for defenders.

## Practical use

Security researchers can learn about the agentic scaffolding design for vulnerability discovery (file prioritization, parallel multi-instance runs, a final bug-confirmation agent), technical details of notable cases (such as the OpenBSD SACK null-pointer crash and FreeBSD NFS ROP privilege escalation), and concrete defensive recommendations on patch cycles, disclosure processes, and incident-response automation.

## Evidence and limitations

The data are Anthropic's self-reported internal evaluation results; most vulnerabilities remain undisclosed due to coordinated disclosure, so details cannot be independently verified. Memory-safety bugs can be confirmed with tools like Address Sanitizer, but logic bugs lack perfect verification; the N-day exploits target vulnerabilities patched over a year ago and require NET_ADMIN privileges, and the zero-day findings are backed only by SHA-3 hash commitments rather than public evidence.

[Source](https://www.anthropic.com/research/mythos-preview)
