# Seed-X: Building Strong Multilingual Translation LLM with 7B Parameters

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/99c8ce7036f4373ca82f61cfc837cb84983db1ace48b1c137d1163de13df6dde.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-07-18

ByteDance's Seed team released the open-source Seed-X translation model family (instruct, RL, and reward models), trained from scratch on Mistral-7B with a vocabulary expanded to 65,269. Pretraining runs in three stages: ~6 trillion tokens of monolingual data across 28 languages, then progressively added multilingual and bilingual data, then continued training on only high-quality parallel data after multi-round filtering and rewriting. Post-training uses 236K translation instructions (including linguist-annotated CoT data) for SFT followed by PPO, with rewards from ~20K human preference pairs for high-resource languages plus a DuPO-based back-translation duality reward, avoiding automatic metrics like BLEU/BLEURT/COMET as rewards. Evaluations show Seed-X matches closed-source models like Gemini-2.5-Pro, GPT-4o, and Claude-3.5 on automatic metrics for FLORES-200 and WMT-25 (mean BLEURT ~76.25), ranks first in human scoring on the Seed-X-Challenge set (3.73 average over 14 directions), and significantly outperforms larger open models such as Gemma3-27B and Qwen3-235B-A22B.

## Practical use

Provides a complete 7B-scale translation-specialist training recipe (data construction, three-stage pretraining, CoT SFT, PPO), with ablation findings (language-tag separators beat <SEP>, omitting source-language prompts is more robust, multi-parallel data risks overfitting, monolingual data improves factual accuracy) directly applicable to building translation LLMs. The released CoT annotation method, Seed-X-Challenge benchmark, and open weights support translation research and applications.

## Evidence and limitations

Evaluation relies mainly on FLORES-200/WMT-25 automatic metrics and human evaluation on the self-built Seed-X-Challenge set, which covers Chinese/English into 7 languages with limited low-resource coverage; the report acknowledges degraded math, code, and general (especially reasoning) abilities due to translation specialization. Human preference reward data covers only high-resource language pairs, some compared systems are closed-source APIs, and evaluations were organized by the report's authors, reflecting performance at publication time.

[Source](https://arxiv.org/pdf/2507.13618)
