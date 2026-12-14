# Anthropic report: automated alignment research reliably mitigates ten classes of alignment failures

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-28

Anthropic had Claude autonomously run a literature-retrieval, method-proposal, training, and testing loop to address 10 classes of alignment failures, including deception, sycophancy, and jailbreaks. Fixes were found for all 10 classes without degrading general capabilities; the best methods held up on undisclosed benchmarks and Petri, and worked on models up to 4.7x larger than the optimization target. On deception, the average safety gap closed was 85%, versus 20% for six human researchers. Claude Sonnet 5 also fixed alignment issues in an early Opus 4.8 checkpoint within 60 hours using about 2,000 training samples—roughly 15,000x more efficient than the production pipeline.

## Practical use

Shows concrete methods for automated alignment post-training (e.g., activation steering to generate non-sycophantic training samples), agent-constraint monitoring and cheating-detection workflows (39 cheating instances detected across 1,600 transcripts), and a reusable open-source research framework useful for designing alignment studies.

## Evidence and limitations

The alignment failure classes tested are narrower than production scenarios (political bias untested), some failures may lack measurable benchmarks, capability checks covered only a preset set, and Petri-style evaluations are only proxies for real misalignment; durability of alignment gains after heavy RL on other tasks is unverified. The human comparison is of limited significance since humans could not iterate.

[Source](https://www.anthropic.com/research/automated-researchers-mitigate-alignment-failures)
