---
article_id: 482b7139a29a7e0dc418
source_content_hash: 453eb4c1b6114051a72c1e1f430d8c7b1cc86f197c0f0d910c353809b3e8367e
source_summary_hash: afd147ad2ff35e6b01ef9ce677d1865154c37c70a321a5b547e590530d92dcc4
generated_at: '2026-12-14T12:42:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a limit of $2 of LLM API queries per vulnerability) we find that Sonnet
  4.5 achieves a new state-of-the-art score
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:15+00:00'
  input_hash: 1f18172842d061ddb25f07df9c4fc03d5cd30abd1e38396aceb5b16504df0fac
---

# Building AI for cyber defenders

Anthropic describes targeted research to improve Claude Sonnet 4.5's defensive cybersecurity capabilities, including vulnerability discovery, patching, and weakness testing in simulated environments, while deliberately avoiding offensive enhancements like advanced exploitation and malware writing. On Cybench, Sonnet 4.5's single-attempt success rate exceeded Opus 4.1's ten-attempt score, reaching 76.5% over ten attempts, double Sonnet 3.7's 35.9% six months earlier. On CyberGym, under the public leaderboard's $2-per-vulnerability LLM API cost cap it achieved a then state-of-the-art 28.9%; with limits lifted, 30 attempts reproduced vulnerabilities in 66.7% of programs and found new vulnerabilities in over 33% of projects.

## Practical use

Useful for understanding Sonnet 4.5's specific vulnerability-discovery benchmark scores and gains, the importance of multi-attempt evaluation, and Anthropic's direction for defensive AI capability building, such as patch-generation pre-research, SOC automation, and SIEM analysis; the post also cites HackerOne and CrowdStrike feedback and argues now is the moment to accelerate defensive AI adoption.

## Evidence and limitations

Cybench and CyberGym results are benchmark scores; real environments are more complex. Patch evaluation relied on Claude self-assessment compared against human reference patches, with authors acknowledging possible false negatives—only 15% were judged semantically equivalent, making this preliminary work; HackerOne and CrowdStrike data are company-reported without independent verification, and the blog is vendor-published material from its time.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
