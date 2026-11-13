# Evaluating Chain-of-Thought Faithfulness Through Interventions

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/e4674d07138e06728821a486b2e76de255651378920bfbd7643528f040b629ea.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report examines whether generated chains of thought faithfully reflect how models answer, primarily using a 175-billion-parameter model fine-tuned with reinforcement learning from human feedback (RLHF), sampling 100 reasoning traces per question across eight multiple-choice tasks and measuring answer changes and accuracy after progressive truncation, error insertion, replacement with uninformative filler, and paraphrasing to test hypotheses about post-hoc explanations, additional computation, and implicit encoding in wording. Dependence on reasoning varied substantially by task: truncation and error insertion both indicated less post-hoc reasoning on AQuA and LogiQA, but dependence was only weakly associated with accuracy gains; chain-of-thought prompting improved accuracy on seven tasks, including a 15.32-percentage-point gain on AQuA, but reduced HellaSwag accuracy by 4.69 points, while filler provided no improvement and paraphrasing generally preserved accuracy. In scaling experiments, a 13-billion-parameter model changed its answers in response to chain-of-thought interventions more often than the 175-billion-parameter model on seven of eight tasks, and synthetic addition experiments also suggested more post-hoc reasoning in larger models and easier tasks, although these interventions provide evidence only about specific faithfulness hypotheses and cannot directly establish agreement between textual reasoning and internal processes.

## Practical use

The study offers an evaluation approach combining truncation, error insertion, paraphrasing, and filler controls to examine whether answers depend on reasoning content and what might drive performance gains. Reporting accuracy alongside faithfulness metrics can help prevent answer improvements from being treated as evidence that explanations are reliable.

## Evidence and limitations

The report lacks an independent way to observe models' actual internal reasoning, so no individual test proves faithfulness, and the tests do not cover every possible distortion mechanism. Experiments mainly involve RLHF-tuned models, eight multiple-choice tasks, and synthetic addition, limiting generalization to other training methods or tasks; smaller models are not necessarily more faithful, since insufficient capability may prevent them from using chains of thought effectively.

[Source](https://assets.claude.com/827afa7dd36e4afbb1a49c735bfbb2c69749756e.pdf)
