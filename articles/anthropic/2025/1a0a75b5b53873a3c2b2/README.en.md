# Erasing Conceptual Knowledge from Language Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/bf4a2db38f11ac6e75fae0b83a3d391deb95e63f72b405dc0588a478ad08624c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-07-21

The report proposes Erasure of Language Memory (ELM), which treats an LLM as a classifier of its own knowledge: using 'expert'/'novice' prefix prompts to get class-conditional logits, it fine-tunes a low-rank adapter (LoRA, rank 4, applied to early layers 4-7 of Zephyr, eta=500) so the model matches the 'novice' conditional distribution on target concepts, with a retention loss Lretain preserving general capability and an additional fluency loss Lfluency for small models. On WMDP-bio/cyber and Harry Potter erasure tasks, ELM drops erased-concept MCQ scores to near-random ~25%-33% for Zephyr-7B, Llama3-8B, Qwen2.5-32B, and Llama3-70B, with small MMLU drops (e.g., Zephyr-7B from 58.5 to 56.6) and lower reverse perplexity than RMU and RepNoise. No recovery of erased knowledge was seen under GCG and BEAST attacks within 5000 optimization steps, while fine-tuning attacks only partially recovered it (Bio 29.7% to 42.2%); ablations show the erasure, retention, and fluency losses correspond to innocence, specificity, and seamlessness respectively.

## Practical use

Readers learn a concept-level unlearning method that uses model self-classification as its objective, plus systematic comparisons with RMU, RepNoise, and WHP, useful for designing or evaluating LLM knowledge erasure. Ablations and hyperparameter analysis (layer choice, LoRA rank, eta) aid reproduction, and code and data are open-sourced at elm.baulab.info.

## Evidence and limitations

Evaluation uses WMDP, Harry Potter, and other MCQ benchmarks with self-built metrics (R-PPL, linear probing) and is limited to English corpora. Erasure slightly degrades accuracy on semantically adjacent safe concepts, may affect other knowledge for deeply interconnected concepts, and generated text can be semantically incoherent; the report itself notes that erasure metrics detecting no residual knowledge do not imply absolute deletion, and the technique could be misused to erase legitimate knowledge.

[Source](https://arxiv.org/pdf/2410.02760)
