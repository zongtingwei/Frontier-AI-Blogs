# Building AI for Cyber Defenders: Evaluating Claude Sonnet 4.5's Security Capabilities

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-29

Anthropic describes training Claude to find and patch code vulnerabilities and test simulated security infrastructure, bringing Claude Sonnet 4.5's cybersecurity performance to or above that of Opus 4.1, released two months earlier. Reported results include a 76.5% success rate within 10 attempts on Cybench, compared with 35.9% for Sonnet 3.7 six months earlier; on CyberGym, it set a new record of 28.9% under a $2-per-vulnerability budget, reproduced vulnerabilities in 66.7% of programs when allowed 30 attempts, and found new vulnerabilities in more than 33% of projects through repeated attempts. The post also discusses the DARPA AI Cyber Challenge and the Safeguards team's handling of misuse cases such as “vibe hacking,” and encourages defenders to begin experimenting with AI security applications promptly.

## Practical use

Concrete success rates and cost figures for Claude models on public benchmarks such as Cybench and CyberGym help assess their practical capabilities in vulnerability discovery and patching. A patch-generation experiment, in which 15% of patches were judged semantically equivalent to human reference patches, and feedback from HackerOne and CrowdStrike offer reference points for designing AI-assisted vulnerability remediation workflows.

## Evidence and limitations

The results come from Anthropic's own reporting and a small number of external benchmarks; Cybench and CyberGym use simulated settings or existing vulnerabilities rather than real-world attack-and-defense conditions, while Claude's own assessment of patch quality against reference patches is subject to false negatives. Partners' reported efficiency gains lack independent verification, and the post explicitly notes that many capabilities remained early-stage and below professional security practitioners' abilities, with no capability enhancements at the time specifically targeting advanced exploitation or malware development.

[Source](https://www.anthropic.com/research/building-ai-cyber-defenders)
