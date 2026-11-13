# From Hard Refusals to Safe-Completions: Output-Centric Safety Training

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/9cb80259eb1b4c7aeb781043ef01878db40f6e33e2d265463131a7fe2fbb9f69.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-11

The report introduces safe-completion training, shifting the focus from inferring user intent to decide whether to answer or refuse toward constraining whether outputs materially facilitate harm: supervised fine-tuning teaches direct answers, safe high-level answers and refusals with redirection, while reinforcement learning multiplies safety and helpfulness scores, assigns zero reward to severe violations, and rewards compliant answers and safe alternatives. Controlled experiments hold architecture, training data and other training arrangements constant while comparing the two strategies, alongside comparisons of the then-current o3 and GPT-5 Thinking models; four responses are generated for each of approximately 9,000 safety-related prompts, with controlled results showing improved safety on dual-use prompts and more than a 1-point gain on a four-point helpfulness scale for safe responses to malicious prompts, while 2,000 illicit-behavior prompts reviewed by groups of three to five people yield helpfulness win rates of 53% for safe completions and 30% for the refusal baseline. On 620 biorisk-related prompts, controlled models maintain similar safety while gaining approximately 0.5 points in helpfulness; in the production-model comparison, medium- and high-risk responses together account for 14.7% of GPT-5 Thinking responses already classified as unsafe, versus 42.7% for o3, indicating lower severity among residual failures in the evaluation.

## Practical use

The study provides a reference for dual-use question-answering safety training that incorporates violation severity, direct assistance and safe alternatives into rewards. It supports separately evaluating violation rates, failure severity and the helpfulness of safe responses instead of relying solely on refusal rates.

## Evidence and limitations

Production models differ in architecture, data and overall capabilities, so their improvements cannot all be attributed to safe completions; automated evaluation depends on policy and intent classifications, helpfulness statistics are conditional on safe responses, severity percentages require attention to their denominators, human judgments are subjective, and safety declines slightly for some malicious illicit-behavior prompts in the controlled experiments. Biorisk findings concern text-response evaluations, not wet-lab experiments or verified reductions in real-world harm.

[Source](https://cdn.openai.com/pdf/be60c07b-6bc2-4f54-bcee-4141e1d6c69a/gpt-5-safe_completions.pdf)
