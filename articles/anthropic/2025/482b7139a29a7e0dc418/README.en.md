# Building AI for cyber defenders

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic describes targeted research to improve Claude Sonnet 4.5's defensive cybersecurity capabilities, including vulnerability discovery, patching, and weakness testing in simulated environments, while deliberately avoiding offensive enhancements like advanced exploitation and malware writing. On Cybench, Sonnet 4.5's single-attempt success rate exceeded Opus 4.1's ten-attempt score, reaching 76.5% over ten attempts, double Sonnet 3.7's 35.9% six months earlier. On CyberGym, under the public leaderboard's $2-per-vulnerability LLM API cost cap it achieved a then state-of-the-art 28.9%; with limits lifted, 30 attempts reproduced vulnerabilities in 66.7% of programs and found new vulnerabilities in over 33% of projects.

## Practical use

Useful for understanding Sonnet 4.5's specific vulnerability-discovery benchmark scores and gains, the importance of multi-attempt evaluation, and Anthropic's direction for defensive AI capability building, such as patch-generation pre-research, SOC automation, and SIEM analysis; the post also cites HackerOne and CrowdStrike feedback and argues now is the moment to accelerate defensive AI adoption.

## Evidence and limitations

Cybench and CyberGym results are benchmark scores; real environments are more complex. Patch evaluation relied on Claude self-assessment compared against human reference patches, with authors acknowledging possible false negatives—only 15% were judged semantically equivalent, making this preliminary work; HackerOne and CrowdStrike data are company-reported without independent verification, and the blog is vendor-published material from its time.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
