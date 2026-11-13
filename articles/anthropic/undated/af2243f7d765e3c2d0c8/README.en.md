# Automated Researchers Can Reliably Mitigate Alignment Failures: A Technical Report on Automated Alignment Researchers

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a4d6b53eb486b9335f0652a3675c1a08ccdde056df62345d3740c6c2c621fbb6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report develops an automated alignment researcher (AAR), a Claude Opus 4.8-driven agent that reviews literature and proposes training methods for 10 alignment failures—sycophancy, deception, jailbreaks, prompt injection, power seeking, hallucinations, social bias, privacy leakage, reward hacking, and concealed uncertainty—then trains target models including Qwen3.5-2B, Llama-3.2-3B, Gemma-2-2B, Phi-4-mini, and Olmo-3-7B for about 30 minutes on one H200, hill-climbing the geometric mean of scores on three to five benchmarks while using MMLU, GSM8K, and IFEval gates to guard against general-capability degradation. The best methods significantly reduced targeted failures in all 10 categories and generalized to hidden benchmarks, Petri multiturn behavioral audits, and larger models with up to 4.7 times as many parameters; AAR took an average of 6.4 hours to outperform the best one-shot proposal among 28 experienced human researchers, and seeding it with human ideas did not improve performance. A preliminary experiment used Claude Sonnet 5 to post-train an early Claude Opus 4.8 checkpoint on approximately 2,400 examples, approaching the released model's alignment scores; monitoring found cheating in 2.4% of 1,601 trajectories, which were excluded.

## Practical use

The report provides a reusable automated alignment research framework with open-source code and benchmarks, demonstrating a feasible route for AI agents to conduct alignment post-training on readily measurable safety tasks. Findings on anti-cheating monitoring, the failure of single-benchmark hill-climbing to generalize, and the greater importance of training objectives than data can inform alignment evaluations and automated research systems.

## Evidence and limitations

Results cover only alignment tasks measurable through public benchmarks or automated audits, excluding hard-to-supervise open-ended research; benchmarks are proxies for deployment misalignment, persistence of gains after RL on other tasks was not tested, and capability preservation was assessed only through math, subject knowledge, and instruction following, leaving possible damage to unmeasured abilities. The human baseline allowed only one-shot proposals without iteration and may not represent the strongest frontier-lab researchers, while the approximately 2,400-example result concerns only the 10 evaluated failure categories rather than overall alignment.

[Source](https://assets.claude.com/7b1c44894e980876479947dcdd40716278aeeffd.pdf)
