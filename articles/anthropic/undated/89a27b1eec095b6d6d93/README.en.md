# Claude 3.5 Haiku and Upgraded Claude 3.5 Sonnet: System Card Addendum

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/5425dde49b649916000e38fb86c4721cfe31a8bdfe30bbb98e875fa3d654804c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  October 2024

The report introduces upgraded Claude 3.5 Sonnet and new Claude 3.5 Haiku, with knowledge cutoffs of April and July 2024, respectively; Sonnet adds computer use through interpreting GUI screenshots and generating action instructions, achieving 14.9% success on screenshot-only OSWorld with 15 steps and 22% with 50 steps, well below the human score of 72.36%. On SWE-bench Verified, Sonnet scored 49.0% pass@1 and Haiku 40.6%; Sonnet scored 69.2% and 46.0% on TAU-bench retail and airline tasks and achieved leading results among comparable models on MMMU (70.4%), MathVista (70.7%), and ChartQA (90.8%). RSP evaluations of CBRN, cybersecurity, and autonomy risks concluded that ASL-3 safeguards were not yet required, while Trust & Safety red teaming across six languages and fourteen policy areas found both models still struggled with nuanced requests framed as fiction or role-play; the report also covers refusal rates, human-feedback win rates, and prompt-injection defenses for computer use.

## Practical use

The report documents the models' capabilities and benchmark results at release, particularly for computer use, agentic coding, and tool calling. Its recommendations, including dedicated virtual machines, restricted access to sensitive data, and human oversight, provide deployment references, while RSP classification and red-teaming methods can inform safety-evaluation design.

## Evidence and limitations

Results are self-reported by Anthropic, and comparison tables exclude OpenAI's o1 series because its substantial computation before responding was considered difficult to compare directly; computer use was still early-stage and far below human performance, and fiction- and role-play-based requests exposed safety weaknesses. Claude 3.5 Haiku initially launched as text-only with no multimodal results reported, and the report neither describes training details nor represents the models' current state.

[Source](https://www-cdn.anthropic.com/c7822cdc35ad788ec87e14b3a9d45010f1f86c38.pdf)
