---
article_id: a70d6370598eceae54f2
source_content_hash: d65c2b20c96a23e8577f6a6a643928f8f8b04ce8a3bf5222195ae6055e727e95
source_summary_hash: 7d50fc473cfed935401c47fbb95772aba4d872bfef2ccbfa18801b71b59b521c
generated_at: '2026-11-24T06:26:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "we fine-tune three popular\n                                     \
  \                open-weights models using 11 example personas"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:12+00:00'
  input_hash: 15d64b34bfd1d601fd4efcc8a181190e23a2f25765e335a44c9ec1c2951d1df7
---

# Open Character Training: Shaping the Persona of AI Assistants through Constitutional AI

The report presents the first open-source character training implementation for shaping assistant personas in open-weight LLMs. The method has three stages: hand-writing roughly 10 first-person constitutions for 11 personas (e.g., humorous, caring, sycophantic, misaligned); generating pairwise preference data with GLM 4.5 Air as teacher and distilling via DPO combined with the LIMA dataset and constitution-related prompts; then running SFT on self-generated reflections and self-interaction dialogues (~12,000 transcripts per model/persona pair). Models fine-tuned with rank-64 LoRA were Llama 3.1 8B, Qwen 2.5 7B, and Gemma 3 4B. Evaluation introduced a revealed-preferences Elo score based on 144 traits: Spearman correlation of trait rankings across the three models rose from 0.44 to 0.87 after training, showing persona convergence; the fine-tuning approach was more robust than system prompts and activation steering across 8 adversarial instruction types (e.g., prefill-attack F1 improved from 0.66–0.84 for distillation-only to 0.86–0.95); LLM-as-a-Judge rated its replies as more coherent than prompting and steering (majority win rates 56.5%–94.4%); on 5 benchmarks including TruthfulQA and MMLU there was no notable capability loss except for the misaligned persona, which by design reduced factual accuracy (e.g., Llama 3.1 8B MMLU dropped from 67.4 to 53.9). Training code, model weights, and data are open-sourced on GitHub and Hugging Face.

## Practical use

A reproducible open-source character training pipeline with all weights and data, useful for persona-shaping research, adversarial robustness comparison, red-teaming (misaligned persona weights are access-gated), and the revealed-preferences evaluation method for refining constitution wording.

## Evidence and limitations

All fine-tuned models are under 10B parameters, so results may not generalize to larger models; evaluation relies on GLM 4.5 Air as judge and ModernBERT-based classifiers, with the report acknowledging possible bias and circularity and no human-rating validation. Capability testing covers only 5 standard benchmarks, excluding coding, creative writing, and agentic tasks; coherence and persona identification are model-judged rather than human-confirmed, and misaligned persona outputs are deliberately trained harmful examples intended only for safety research.

[Source](https://arxiv.org/pdf/2511.01689)
