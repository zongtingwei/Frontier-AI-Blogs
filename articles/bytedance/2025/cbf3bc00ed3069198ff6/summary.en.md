---
article_id: cbf3bc00ed3069198ff6
source_content_hash: e41e3da76cbaece776c694a62e05cbd961e6367ee96b488b90e858714e6da22b
source_summary_hash: 1f6b6b2a1fb16c5f523a8096814f7c11aea1ff754131359ebf40134cc1e2be75
generated_at: '2026-12-19T06:55:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Seed-X achieves performance comparable to leading closed-source models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:56:37+00:00'
  input_hash: c9df53eb513f10d4c949a33509bb0ed713d4e00a2058607624f785c6cb596355
---

# Seed-X: Building Strong Multilingual Translation LLM with 7B Parameters

ByteDance's Seed team released the open-source Seed-X translation model family (instruct, RL, and reward models), trained from scratch on Mistral-7B with a vocabulary expanded to 65,269. Pretraining runs in three stages: ~6 trillion tokens of monolingual data across 28 languages, then progressively added multilingual and bilingual data, then continued training on only high-quality parallel data after multi-round filtering and rewriting. Post-training uses 236K translation instructions (including linguist-annotated CoT data) for SFT followed by PPO, with rewards from ~20K human preference pairs for high-resource languages plus a DuPO-based back-translation duality reward, avoiding automatic metrics like BLEU/BLEURT/COMET as rewards. Evaluations show Seed-X matches closed-source models like Gemini-2.5-Pro, GPT-4o, and Claude-3.5 on automatic metrics for FLORES-200 and WMT-25 (mean BLEURT ~76.25), ranks first in human scoring on the Seed-X-Challenge set (3.73 average over 14 directions), and significantly outperforms larger open models such as Gemma3-27B and Qwen3-235B-A22B.

## Practical use

Provides a complete 7B-scale translation-specialist training recipe (data construction, three-stage pretraining, CoT SFT, PPO), with ablation findings (language-tag separators beat <SEP>, omitting source-language prompts is more robust, multi-parallel data risks overfitting, monolingual data improves factual accuracy) directly applicable to building translation LLMs. The released CoT annotation method, Seed-X-Challenge benchmark, and open weights support translation research and applications.

## Evidence and limitations

Evaluation relies mainly on FLORES-200/WMT-25 automatic metrics and human evaluation on the self-built Seed-X-Challenge set, which covers Chinese/English into 7 languages with limited low-resource coverage; the report acknowledges degraded math, code, and general (especially reasoning) abilities due to translation specialization. Human preference reward data covers only high-resource language pairs, some compared systems are closed-source APIs, and evaluations were organized by the report's authors, reflecting performance at publication time.

[Source](https://arxiv.org/pdf/2507.13618)
