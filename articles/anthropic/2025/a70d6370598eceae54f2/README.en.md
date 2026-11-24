# Open Character Training: Shaping the Persona of AI Assistants through Constitutional AI

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/856dd735ca1ac2dce7b03f143cd1817839c931ba0eb8f104beaf577a3170ed33.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-03

The report presents the first open-source character training implementation for shaping assistant personas in open-weight LLMs. The method has three stages: hand-writing roughly 10 first-person constitutions for 11 personas (e.g., humorous, caring, sycophantic, misaligned); generating pairwise preference data with GLM 4.5 Air as teacher and distilling via DPO combined with the LIMA dataset and constitution-related prompts; then running SFT on self-generated reflections and self-interaction dialogues (~12,000 transcripts per model/persona pair). Models fine-tuned with rank-64 LoRA were Llama 3.1 8B, Qwen 2.5 7B, and Gemma 3 4B. Evaluation introduced a revealed-preferences Elo score based on 144 traits: Spearman correlation of trait rankings across the three models rose from 0.44 to 0.87 after training, showing persona convergence; the fine-tuning approach was more robust than system prompts and activation steering across 8 adversarial instruction types (e.g., prefill-attack F1 improved from 0.66–0.84 for distillation-only to 0.86–0.95); LLM-as-a-Judge rated its replies as more coherent than prompting and steering (majority win rates 56.5%–94.4%); on 5 benchmarks including TruthfulQA and MMLU there was no notable capability loss except for the misaligned persona, which by design reduced factual accuracy (e.g., Llama 3.1 8B MMLU dropped from 67.4 to 53.9). Training code, model weights, and data are open-sourced on GitHub and Hugging Face.

## Practical use

A reproducible open-source character training pipeline with all weights and data, useful for persona-shaping research, adversarial robustness comparison, red-teaming (misaligned persona weights are access-gated), and the revealed-preferences evaluation method for refining constitution wording.

## Evidence and limitations

All fine-tuned models are under 10B parameters, so results may not generalize to larger models; evaluation relies on GLM 4.5 Air as judge and ModernBERT-based classifiers, with the report acknowledging possible bias and circularity and no human-rating validation. Capability testing covers only 5 standard benchmarks, excluding coding, creative writing, and agentic tasks; coherence and persona identification are model-judged rather than human-confirmed, and misaligned persona outputs are deliberately trained harmful examples intended only for safety research.

[Source](https://arxiv.org/pdf/2511.01689)
