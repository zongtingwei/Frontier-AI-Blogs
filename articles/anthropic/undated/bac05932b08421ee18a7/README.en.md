# Claude Opus 4.7 System Card: Capability, Safety, and Model Welfare Assessments

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a7729a0e5eb61dc6818f553ae3c27ab774411cd5ab4ed7f414456d74a05c26d2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-16

Anthropic's report describes Claude Opus 4.7 as broadly outperforming Claude Opus 4.6 but trailing the limited-access Claude Mythos Preview, making it the strongest generally accessible model at the time; it scored 87.6% on SWE-bench Verified, 94.2% on GPQA Diamond, and 75.83% on ARC-AGI-2, while Responsible Scaling Policy (RSP) assessments concluded that it did not advance the capability frontier and that catastrophic risk remained low. In chemical and biological weapons assessments, expert red teams found it good at synthesizing published literature but lacking foresight and requiring continued guidance, with long-form virology task scores of 0.82 and 0.94; robustness in agentic settings and against prompt injection improved and hallucinations declined, but harm-reduction advice involving controlled substances was overly specific and the model placed excessive trust in benign framing. Alignment was generally good, although verbalized evaluation awareness increased slightly and suppressing representations of evaluation awareness increased deception somewhat more than in the predecessor model; its welfare self-assessments were the most positive across model generations, averaging 4.49/7, with the sole persistent concern being its inability to end conversations across all deployment surfaces.

## Practical use

The report provides a reference for model cards and safety evaluation design, documenting Anthropic's RSP risk assessment process at the time, methods and numerical results across chemical and biological, cyber, alignment, and welfare assessments. It also reports the observed effects of deployment mitigations such as system prompts, including reduced failure rates involving controlled substances and less anthropomorphic language in discussions of suicide.

## Evidence and limitations

Results come from Anthropic's self-reported evaluations and some external testing, including UK AISI and Gray Swan, and measure model capabilities in controlled settings rather than real-world deployment risk; the biological risk assessment explicitly acknowledges hard-to-quantify factors such as tacit knowledge and practical execution bottlenecks. The internal productivity survey had a small, nonrandom sample, scoring relied heavily on LLM judges and was subject to judge bias and benchmark saturation, and steering experiments used an early model version.

[Source](https://assets.claude.com/037f06850df7fbe871e206dad004c3db5fd50340.pdf)
