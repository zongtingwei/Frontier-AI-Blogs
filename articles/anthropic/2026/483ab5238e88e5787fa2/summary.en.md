---
article_id: 483ab5238e88e5787fa2
source_content_hash: 8d0e84451e064466b3b9e67ab5421852a2e9379d5a56bb4c8de08993cd5db24b
source_summary_hash: 255785548f3891afc593f4e97bb362b899694bd3cd624143ba257817c1e88ec4
generated_at: '2026-12-13T12:40:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we ran Claude over 25 projects (in a variety of languages), and it
  discovered 493 issues
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:16+00:00'
  input_hash: 6cb430008b4981808c36f3c64992469181100de8e5d28ecafd8ce44dd81cade1
---

# Using Claude to reduce the attack surface of code

Anthropic reports using Claude to analyze the attack surface of 25 open source projects (over five million lines of C, C++, Java, PHP, and Python code). Across three methods — default configurations, conflicting configuration combinations, and early reachability — Claude found 493 issues, including 94 configuration combinations that silently disable security controls. In a case study, Claude found that under OpenSSH 10.4's default configuration, unauthenticated clients can reach about 4,500 lines of ML-DSA-44 post-quantum signature parsing code, roughly 16% of sshd's pre-authentication code; fixes landed in versions 10.5/10.6. Anthropic also packaged the three methods into a reusable Claude skill and plans to integrate it into OSS-Scanner.

## Practical use

Introduces a security approach that does not rely on hunting individual vulnerabilities: map code reachability first, then move unnecessarily exposed functionality behind authentication or make it opt-in. Developers can apply the three-step skill workflow (default config, code before hard gating, config combinations) to their own codebases and learn from the fix patterns in the OpenSSH case.

## Evidence and limitations

Results are based on Anthropic's self-selected 25 projects and its self-reported counts, with no stated independent verification rate. The findings are mostly 'expanded attack surface' issues that Anthropic says are not directly exploitable on their own; the OpenSSH fixes were merged by maintainers, but overall effectiveness assessment remains vendor-reported.

[Source](https://www.anthropic.com/research/attack-surface-reduction)
