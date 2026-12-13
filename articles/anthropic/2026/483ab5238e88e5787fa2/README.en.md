# Using Claude to reduce the attack surface of code

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

Anthropic reports using Claude to analyze the attack surface of 25 open source projects (over five million lines of C, C++, Java, PHP, and Python code). Across three methods — default configurations, conflicting configuration combinations, and early reachability — Claude found 493 issues, including 94 configuration combinations that silently disable security controls. In a case study, Claude found that under OpenSSH 10.4's default configuration, unauthenticated clients can reach about 4,500 lines of ML-DSA-44 post-quantum signature parsing code, roughly 16% of sshd's pre-authentication code; fixes landed in versions 10.5/10.6. Anthropic also packaged the three methods into a reusable Claude skill and plans to integrate it into OSS-Scanner.

## Practical use

Introduces a security approach that does not rely on hunting individual vulnerabilities: map code reachability first, then move unnecessarily exposed functionality behind authentication or make it opt-in. Developers can apply the three-step skill workflow (default config, code before hard gating, config combinations) to their own codebases and learn from the fix patterns in the OpenSSH case.

## Evidence and limitations

Results are based on Anthropic's self-selected 25 projects and its self-reported counts, with no stated independent verification rate. The findings are mostly 'expanded attack surface' issues that Anthropic says are not directly exploitable on their own; the OpenSSH fixes were merged by maintainers, but overall effectiveness assessment remains vendor-reported.

[Source](https://www.anthropic.com/research/attack-surface-reduction)
