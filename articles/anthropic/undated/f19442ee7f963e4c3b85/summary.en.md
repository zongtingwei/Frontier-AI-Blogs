---
article_id: f19442ee7f963e4c3b85
source_content_hash: b3d64ba610c43f9d73d598ff57715bce5c2f5dac795187f889919c3200cabd80
source_summary_hash: 6ab0fa3f68e19abee20a59050d1ba4bbcb518d3782957ff1ef11d2833ac9b473
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'We currently evaluate models for three potential sources of catastrophic
  risk: biological capabilities'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: bba4c9dca280c99248ba476c5ad83c20b62030cff801e07adaa408193e9f9148
---

# Claude 3 System Card: Opus, Sonnet, and Haiku, with Claude 3.5 Addenda

This report describes Anthropic's Claude 3 family, released in March 2024—Opus, Sonnet, and Haiku—as multimodal models accepting JPEG, PNG, GIF, and WebP images, trained using Constitutional AI and other methods, with an August 2023 knowledge cutoff and a then-available 200K-token context window despite internal tests supporting at least 1M tokens; Anthropic reports Opus scores of 50.4% on GPQA Diamond zero-shot CoT, 86.8% on MMLU five-shot, 60.1% on MATH zero-shot CoT, 84.9% on HumanEval, and 90.7% on multilingual MGSM zero-shot, Sonnet's 89.2% on AI2D, and Opus's mean Needle In A Haystack recall of 99.4%, including 98.3% at 200K context. Opus's XSTest false-refusal rate falls to 9% from Claude 2.1's 35.1%, and its 46.5% accuracy on the 100Q Hard factuality evaluation is approximately twice Claude 2.1's; Responsible Scaling Policy evaluations of biological, cyber, and autonomous replication and adaptation (ARA) risks do not exceed ASL-3 warning thresholds, resulting in an ASL-2 classification, while the June 2024 addendum reports that Claude 3.5 Sonnet surpasses Claude 3 Opus on GPQA, MMLU, HumanEval, and MathVista, achieves 64% versus Opus's 38% on an internal agentic coding evaluation, and is also classified ASL-2. The October 2024 addendum covers upgraded Claude 3.5 Sonnet and Claude 3.5 Haiku: Sonnet adds computer use, scores 14.9% on screenshot-based OSWorld and 22% with a 50-step allowance versus humans' 72.36%, achieves 49.0% pass@1 on SWE-bench Verified and 69.2% on TAU-bench's retail domain, while Haiku scores 40.6% on SWE-bench Verified; both remain ASL-2 after CBRN, cyber, and autonomous-capability evaluations, with upgraded Sonnet undergoing joint predeployment testing by the US and UK AI Safety Institutes and an independent METR assessment.

## Practical use

The card is a primary source on Claude 3 capabilities, evaluation methods such as GPQA variance handling, Maj@32 majority voting, and long-context retrieval design, and the RSP process for assessing catastrophic risk. Addendum benchmarks support comparisons with contemporary GPT-4 and Gemini models, while agentic coding and computer-use results document frontier models' autonomous-task performance at the time.

## Evidence and limitations

Performance figures are Anthropic-reported benchmarks, and human-preference evaluations rely on noisy crowdsourced and expert ratings in settings that may not represent actual use; catastrophic-risk findings are preliminary under the methods available then and explicitly do not rule out all risk, while experimental biological evaluations may underestimate capabilities because of insufficient elicitation. Computer use was at an early stage with OSWorld performance far below humans, the models lacked web search, refused to identify people in images, and performed less well in low-resource languages; Claude 3.5 addendum results apply to those release versions, not later models.

[Source](https://www-cdn.anthropic.com/c6a80a657af445f40e31afac050f3bf76d3b1404.pdf)
