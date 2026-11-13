---
article_id: eb38ca5fdbfb0f95ce18
source_content_hash: 189cf806ae8cde75109a5976407872bc95a56d232a523281d589598bf1ee55e1
source_summary_hash: 21142898d0f1f3739e20caf774bcc5f7daf19f4b27aefc69faea65fd503652e4
generated_at: '2026-11-13T15:29:39+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: "Claude 3 Opus achieves state-of-the-art results\n           on evaluations\
  \ like GPQA"
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 5020c4b7319c5b5532ffaf837009e3c5efe94ee5f78b29d9a43776387b31ab4e
---

# Claude 3 Model Family: Technical Report and Model Card

The report introduces three multimodal models supporting image inputs—Opus (most capable), Sonnet (balanced), and Haiku (fastest and cheapest)—trained using methods including Constitutional AI, with an August 2023 knowledge cutoff; reported scores include Opus at 86.8% on MMLU 5-shot, 50.4% on GPQA Diamond 0-shot CoT and 59.5% with Maj@32 5-shot, and 90.7% on MGSM 0-shot multilingual mathematics, plus Sonnet at 89.2% on AI2D diagram understanding. Training supported contexts up to approximately 1M tokens, while production offered 200K at launch, with Opus achieving 98.3% average recall on Needle In A Haystack at 200K; Opus's XSTest false-refusal rate fell to 9% from Claude 2.1's 35.1%, and RSP evaluations of biological, cyber, and autonomous replication (ARA) risks found no ASL-3 threshold crossings, assigning all models ASL-2. A June 2024 appendix adds Claude 3.5 Sonnet, which surpassed Opus on several benchmarks, achieved 64% versus Opus's 38% on an internal agentic coding evaluation, reduced XSTest false refusals to 1.7%, and was also assigned ASL-2.

## Practical use

Useful for understanding the Claude 3 models' positioning, benchmark results, long-context and vision limitations, and Anthropic's RSP safety evaluation methods and thresholds. The appendix's comparative data also helps assess Claude 3.5 Sonnet against Opus.

## Evidence and limitations

All results are self-reported by Anthropic, some use internal datasets such as 100Q Hard and agentic coding, and independent verification is lacking; catastrophic-risk evaluations acknowledge possible under-elicitation of capabilities and do not conclusively exclude risk. Image understanding performs worse on low-resolution inputs and can hallucinate, the models lack web retrieval and perform less well in low-resource languages, and the March 2024 report reflects its historical release period, with a June appendix.

[Source](https://www-cdn.anthropic.com/f2986af8d052f26236f6251da62d16172cfabd6e/claude-3-model-card.pdf)
