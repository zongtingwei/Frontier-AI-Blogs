# InstructGPT: Training Language Models to Follow Instructions with Human Feedback

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c1984bb50a5b90fddb895fdc3a0f72e5bc977148c9f63ef6040cbe7a3e1f0d98.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-03-04

The report presents InstructGPT’s three-stage training process: supervised fine-tuning of GPT-3 on human demonstrations, reward-model training on ranked responses, and response optimization using PPO with a KL penalty, with PPO-ptx mixing in pretraining gradients to mitigate capability regressions; the stages use approximately 13,000, 33,000, and 31,000 training prompts, respectively, the reward model has 6 billion parameters, and evaluation combines prompts from customers excluded from training, human preference judgments, and public language-task benchmarks. OpenAI reports that, on the tested prompt distribution, responses from 1.3-billion-parameter InstructGPT are preferred to those from 175-billion-parameter GPT-3; the 175-billion-parameter InstructGPT model achieves preference win rates of 85±3% against original GPT-3 and 71±4% against few-shot-prompted GPT-3 (95% confidence intervals), reduces hallucinations on closed-domain tasks from 41% to 21%, and improves truthfulness and informativeness in human evaluations on TruthfulQA. Mixing in pretraining gradients mitigates but does not eliminate regressions in reading comprehension, translation, and other tasks; toxicity improvements depend on prompts requesting respectful responses, bias benchmarks show no significant improvement, and the model still fabricates facts, accepts false premises, or follows harmful instructions, so the findings establish behavioral improvements under specific evaluation conditions.

## Practical use

The report provides a research reference for instruction-tuning pipelines that combine human demonstrations, response ranking, reward modeling, and pretraining-gradient mixing. Test sets separated by user can assess preferences, hallucinations, toxicity, and existing task capabilities together, avoiding judgments based on a single benchmark.

## Evidence and limitations

The data are almost entirely English, the preferences of approximately 40 annotators and the researchers do not represent universal human values, held-out annotators come from the same vendor, and most comparisons are judged by only one person. Training prioritizes helpfulness to users while final evaluation prioritizes truthfulness and harmlessness; cross-language and code generalization are supported mainly by qualitative examples, and toxicity and bias metrics are proxies that cannot establish safety in real deployment.

[Source](https://arxiv.org/pdf/2203.02155)
