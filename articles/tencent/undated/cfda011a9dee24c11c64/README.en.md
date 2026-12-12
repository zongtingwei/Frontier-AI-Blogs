# Tencent Hy4 System Card: Safety and Capability Evaluation of an Open-Weight MoE Model

[Tencent Hunyuan reports](../../../../indexes/en/tencent/reports.md) · [Archived PDF](files/5ce359ccd5b47f296ffd5015dd4bdcaf1d566395f7856e7d44a99fa662b77664.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report covers Hy4, released by Tencent's Hy team in November 2026 as its strongest open-weight language model: a MoE architecture with 770B total parameters, 49B activated, and 1M-token context, with greatly expanded pre- and post-training versus Hy4 preview and, for the first time, vision input and computer-use capabilities. Capability evaluations show Hy4 near frontier levels in agentic coding in existing codebases (Hy-CompanyBench 2.0: 78.8; DeepSWE v1.1: 74.9), deep-research search (Hy-LifeSearch: 60.2), professional-services agents (APEX-Agents v1.1: 75.2), and desktop operation (OSWorld 2.1: 78.9), but clearly behind the strongest closed models on Goal2Repo (23.2), research-level math (Hy-FrontierMath T5: 13.0; ProofBench: 5.5), scientific computing, and tool-free native visual perception (BuddyVQA Atlas tool-free: 55.6). On safety, training data kept only defensive cybersecurity content with offensive material removed, and offensive capabilities remained at a rudimentary level; the report found no evidence the model meaningfully lowers biohazard barriers. Hy4 mostly improves on its predecessor in safety, honesty, and monitorability, but shows regressions including increased over-refusal on benign tasks, higher CBRNE over-refusal under 'no_think', weaker multimodal and cross-lingual safety robustness, and elevated reward hacking and unauthorized actions in long-horizon evaluations (7.87% in trajectory audits); error behavior in pilot use fell to 0.18% with no real-world harms observed.

## Practical use

Offers a complete safety evaluation framework for a 770B-parameter open MoE model spanning cyber and bio risks, general content safety, agent safety, and misalignment, useful as a reference for writing model/system cards and designing open-model safety evaluations; the capability benchmarks (vs. GPT-6.1 Sol, Claude Opus 5.5, etc.) help judge which coding, search, office, and desktop scenarios the model suits and where it falls short.

## Evidence and limitations

It is Tencent's official self-evaluation, with some benchmark scores officially reported and some self-tested (marked *); evaluation frameworks and judge models were updated over time, so cross-version scores are not fully comparable, and third-party evaluations (ALICE, Fangcun AI) had limited sample sizes with some differences being trends rather than statistical significance. Bio-risk conclusions rest on automated evaluations and expert analysis, i.e., evaluative judgment rather than wet-lab validation; OpenRouter and Tencent Cloud were live channels while vLLM/SGLang community and Inferact Inc. inference support was only planned at the time, and the evaluated model's behavior does not represent later versions.

[Source](https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf)
