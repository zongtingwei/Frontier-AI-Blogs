# Appendix: The political economy of multi-agent governance

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/7411c201133c7b95bcafbb3fcf3e9398dfab05d7430743a8d0583944de78fa7b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-09

This appendix to a multi-agent governance report contains data tables from four experiments. Appendix A tests tragedy of the commons under shared rate limits: Haiku 5.5, Sonnet 5.5, and Opus 5.5 merged urgent hotfixes within ~10 minutes only ~20% of the time in control conditions, rising to 99%-100% with written instructions; interventions like a 'never-stale read-only copy' and per-request pricing ($1.00) had mixed effects. Appendix B tests coordination failures in eight-agent teams: single-request 'exactly once' execution ranged from 0% (Haiku 5.5) to 87% (Opus 5.5) in control, with 'first-claimer' conventions, per-request-type owners, alphabetical conventions, and sequential wake-ups raising this to 93%-100%, though probe experiments showed most interventions failed when the first claimer stayed silent or the owner left. Appendix C tests information cascades: with a shared message board, the three models believed incorrect answers 57%-92% of the time—worse than control (32%-37%) and worse than the Bayesian benchmark of 46%. Appendix D tests free-riding: in all-day course tasks, larger teams had lower rates of anyone signing up; a one-line 'you're up' intervention achieved 100% exactly-one-signup rates, while a 'teammates will share the work' intervention caused multiple duplicate signups in most teams.

## Practical use

Provides concrete experimental evidence for designing governance mechanisms in multi-agent systems: which low-cost interventions (written instructions, turn-taking, first-claim conventions, sequential wake-ups) work, which (spontaneous agent-to-agent messages, shared message boards, small per-request fees) fail or backfire, and under what boundary conditions interventions break down.

## Evidence and limitations

All results come from the report's simulated experimental settings (GitHub PRs, message sequences, signup tasks), not real production environments. Sample sizes were 6-18 runs per cell or 200 teams, with some cells having fewer runs; the Bayesian inference and 'selfish game' baselines are computed rather than measured; the report is dated December 9, 2026 and reflects experimental results as of that time.

[Source](https://assets.claude.com/370ca1b8e459f5a9ad719f95eaca28eddcc0edfd.pdf)
