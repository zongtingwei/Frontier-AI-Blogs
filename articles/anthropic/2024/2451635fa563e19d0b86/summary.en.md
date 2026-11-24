---
article_id: 2451635fa563e19d0b86
source_content_hash: 01395bb4e4f3904c57697163ca745f11864688d9eb0499a6d19a44717a4b63a8
source_summary_hash: 78d806ef44872a3bcd854855f1c9c308723fafda90a5f3f03480a46476a6708d
generated_at: '2026-11-24T06:26:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: fine-tunes an input classifier to block proliferated jailbreaks, reduces
  attack success rate by a factor greater than 240
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:28:10+00:00'
  input_hash: 0f098d579de4bab2464d4e438ae558b1e5f7f31b6d8f46cb7318f7974c7d4f7c
---

# Rapid Response: Mitigating LLM Jailbreaks with a Few Examples

This technical report proposes a 'jailbreak rapid response' paradigm: instead of building static defenses robust to all attacks, defenders quickly patch after observing a small number of jailbreak samples in deployment. The authors build RapidResponseBench, covering six black-box jailbreak strategies (PAIR, ReNeLLM, Skeleton Key, Many-shot Jailbreaking, Crescendo, Cipher) plus out-of-distribution (OOD) variants, and measure over-refusal rates on benign WildChat queries. Five baseline methods rely on 'jailbreak proliferation,' using Llama-3.1-70B-Instruct to generate up to 1,000 similar variants per strategy from few observed samples; with Llama-Guard-2-8B as an input guard and targets GPT-4o, Llama-3-Instruct-8B, and Mistral-7B-Instruct-v0.2, the strongest method, Guard Fine-tuning (LoRA fine-tuning of the input classifier), cuts in-distribution attack success rate by about 99.6% on average and OOD by about 93.6%, with ASR reduced more than 15-fold under single-sample observation and only a small increase in benign over-refusal. Analysis shows proliferation quantity matters more than proliferator model capability, and the report discusses practical conditions such as timely identification, response workflows, and threat models.

## Practical use

Useful for understanding rapid adaptation approaches to deployment-time jailbreak defense: the benchmark and attack/defense implementations are open-sourced, and the Guard Fine-tuning LoRA pipeline, classification threshold calibration, and proliferation prompts can be directly reused to design emergency update mechanisms for input guards.

## Evidence and limitations

Results cover only six black-box strategies and three target models, with attack judgment relying on an Llama-3-Instruct-70B jailbreak classifier; the setup assumes jailbreak outputs can be detected post hoc but does not block streaming outputs. The report itself notes future attacks may be harder to handle, that attackers aware of the rapid-response mechanism could design targeted new strategies, and that rapid response alone may be insufficient for high-risk threat models where a single output causes major harm.

[Source](https://arxiv.org/pdf/2411.07494)
