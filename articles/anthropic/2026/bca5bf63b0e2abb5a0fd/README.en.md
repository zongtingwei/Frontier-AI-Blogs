# Updates to our Usage Policy and cyber safeguards for cryptanalysis

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

The company announced expanded cyber safeguards and usage policy updates prohibiting use of Claude to develop or improve methods for breaking widely used cryptography, or to solve the mathematical problems underlying their security. The safeguards are live on Claude Opus 5.5, Fable 5.2, and Mythos 5.2, are expected to affect less than 0.006% of Opus sessions, and apply to all customers including Cyber Verification Program members. The company notes the restrictions do not target legitimate uses such as adding encryption to applications, developing non-cryptographic quantum algorithms, or fixing cryptographic code defects.

## Practical use

Helps cryptography researchers and developers understand which requests will be blocked, including attack research against current standard algorithms, post-quantum replacements, or secure communication protocol design, while clarifying that fixing outdated cipher suites, weak random seeds, and similar vulnerabilities remains allowed. False positives can be reported via /feedback in Claude Code.

## Evidence and limitations

The safeguards may misfire on legitimate work, including new cryptographic designs and overlapping mathematical research in number theory and computational complexity theory; the company says it will keep refining to reduce false positives. The 0.006% expected impact figure was a company estimate at the time.

[Source](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
