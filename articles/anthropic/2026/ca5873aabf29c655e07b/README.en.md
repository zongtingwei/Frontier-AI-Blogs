# Claude Opus 5 System Card: Technical Report Summary

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/897768f0f6f1724f3109279ab3f6458c9fbf496b56d5d2be14cab3a4f91ca472.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-07-24

Anthropic's July 2026 Claude Opus 5 system card reports predeployment safety and capability evaluations: under its RSP, overall alignment risk is assessed as extremely low, automated AI R&D capability remains below the threshold, and chemical and biological risk is treated as CB-1, covering non-novel weapons, with ASL-3 safeguards retained; cybersecurity evaluations spanning ExploitBench, OSS-Fuzz, Firefox 147, CyScenarioBench, ExploitGym, and UK AISI tests place it above Opus 4.8 but below Mythos 5, with an average of 10.14 capability flags captured and 99 full ACEs on ExploitBench, plus 131/250 full exploits on Firefox 147. The report gives a 96.34% harmless-response rate for single-turn harmful API requests, a 0.09% overrefusal rate on benign requests, and substantially improved prompt-injection robustness, with a 2.0% attack success rate within 15 attempts on IPI; fewer than 0.01% of monitored completions attempt to evade safety classifiers or network restrictions, with no signs of sandbagging, although factual hallucinations are slightly more frequent than in Opus 4.8 and confident answers of questionable validity increase. Reported capabilities include 96.0% on SWE-bench Verified, a perfect 42/42 on IMO 2026, 90.42% on ARC-AGI-2, and 70.57% on OSWorld 2.0, mostly leading results at publication; model-welfare assessments report the highest self-rated emotional score at 4.66/7 and a mean self-assessed probability of moral patienthood of 41%, versus 24% for Mythos 5.

## Practical use

The report documents Opus 5's release-time safety methods and conclusions, including RSP threshold decisions, CB evaluations with Dyno Therapeutics on RNA sequence design and AAV capsid packaging prediction, cybersecurity capability tiers, adaptive prompt-injection testing, behavioral audits, and model-welfare interviews. Its procedures and data provide a reference for comparing evaluation approaches across model system cards.

## Evidence and limitations

All results are Anthropic-reported evaluations from the July 2026 release, mostly conducted internally with some private benchmarks or internal implementations; biological sequence and protein design evaluations use automated proxy metrics without wet-lab or clinical validation, and the UK AISI cyber range is small and lacks active defenses. Behavioral audit conclusions are constrained by evaluation awareness and scenario coverage, with the report acknowledging insufficient coverage of multiagent subagent scenarios.

[Source](https://www-cdn.anthropic.com/b514064af1408018e64b1ad24e7d5e75850b4ffd/Claude%20Opus%205%20System%20Card.pdf)
