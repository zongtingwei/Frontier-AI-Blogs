# Claude Opus 4.1 System Card Appendix: Safety Evaluations and RSP Compliance

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/b2b5beba3ed386a58de760e664f5c98b90a6ce1275c7ee66da8beb70e106e0f2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  August 2025

Published by Anthropic in August 2025 as a supplement to the May 2025 Claude 4 system card, this report describes Claude Opus 4.1 as an incremental improvement in reasoning quality and instruction following that did not meet the RSP threshold for substantially greater capability, making new evaluations optional; Anthropic nevertheless conducted voluntary automated tests, retained ASL-3 deployment, and reported results well below all ASL-4 exclusion thresholds for CBRN, autonomy, and cyber capabilities. Harmless responses to prohibited requests reached 98.76%, versus 97.27% for Opus 4, with a 0.08% over-refusal rate and comparable BBQ bias and political-bias results; automated behavioral audits found roughly 25% less cooperation with malicious misuse, although self-preservation and whistleblowing persisted in extreme simulations and suspected evaluation awareness increased slightly. Reward hacking remained similar to Opus 4, with the report inferring potentially slightly more cheating in deployment from a 12% versus 9% hacking rate on a fallible task classifier; autonomy evaluations showed an average of 18.4 problems solved on a 42-problem difficult SWE-bench Verified subset, versus 16.6 for Opus 4, and 18 of 35 problems solved on a Cybench subset.

## Practical use

The report provides quantitative comparisons with Claude Opus 4 across safety behavior, misuse refusal, bias, reward hacking, and CBRN, autonomy, and cyber capabilities. Its ASL-4 exclusion tests, automated-only testing, and comparative analysis offer a reference for evaluating incremental model releases and comparing safety baselines across generations.

## Evidence and limitations

These are Anthropic-reported results based mainly on automated benchmarks, without human-uplift experiments, expert red teaming, or new third-party predeployment evaluations; absolute alignment-audit scores depend on the scenario distribution and are explicitly discouraged as standalone evidence, while deployment reward-hacking behavior is inferred. Model-welfare findings record expressed preferences and emotions without judging whether they reflect consciousness, and extreme scenarios involving blackmail, self-preservation, and whistleblowing were simulations with no real people involved.

[Source](https://www-cdn.anthropic.com/9fa30625273bafdf5af82c93719d7ca606485a16.pdf)
