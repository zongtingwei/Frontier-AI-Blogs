---
article_id: 4b8cf107df7118e0ffe8
source_content_hash: fd6498271feb7055bde7fab011d3f9b983b8fb509fee89adff4a7a22e329051e
source_summary_hash: 1245f23faeac65348f00df455af49f6e6316cec497ca65191106e775deb1513f
generated_at: '2026-11-13T15:46:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: outputs from the 1.3B parameter InstructGPT model are preferred to
  outputs from the 175B GPT-3,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 03144f72d81fa257ae3a5bc4b5a0cef7088e40ae740c3274597f533bcdc64af0
---

# InstructGPT: Training Language Models to Follow Instructions with Human Feedback

The report presents InstructGPT’s three-stage training process: supervised fine-tuning of GPT-3 on human demonstrations, reward-model training on ranked responses, and response optimization using PPO with a KL penalty, with PPO-ptx mixing in pretraining gradients to mitigate capability regressions; the stages use approximately 13,000, 33,000, and 31,000 training prompts, respectively, the reward model has 6 billion parameters, and evaluation combines prompts from customers excluded from training, human preference judgments, and public language-task benchmarks. OpenAI reports that, on the tested prompt distribution, responses from 1.3-billion-parameter InstructGPT are preferred to those from 175-billion-parameter GPT-3; the 175-billion-parameter InstructGPT model achieves preference win rates of 85±3% against original GPT-3 and 71±4% against few-shot-prompted GPT-3 (95% confidence intervals), reduces hallucinations on closed-domain tasks from 41% to 21%, and improves truthfulness and informativeness in human evaluations on TruthfulQA. Mixing in pretraining gradients mitigates but does not eliminate regressions in reading comprehension, translation, and other tasks; toxicity improvements depend on prompts requesting respectful responses, bias benchmarks show no significant improvement, and the model still fabricates facts, accepts false premises, or follows harmful instructions, so the findings establish behavioral improvements under specific evaluation conditions.

## Practical use

The report provides a research reference for instruction-tuning pipelines that combine human demonstrations, response ranking, reward modeling, and pretraining-gradient mixing. Test sets separated by user can assess preferences, hallucinations, toxicity, and existing task capabilities together, avoiding judgments based on a single benchmark.

## Evidence and limitations

The data are almost entirely English, the preferences of approximately 40 annotators and the researchers do not represent universal human values, held-out annotators come from the same vendor, and most comparisons are judged by only one person. Training prioritizes helpfulness to users while final evaluation prioritizes truthfulness and harmlessness; cross-language and code generalization are supported mainly by qualitative examples, and toxicity and bias metrics are proxies that cannot establish safety in real deployment.

[Source](https://arxiv.org/pdf/2203.02155)
