---
article_id: b3216f67a85632a48607
source_content_hash: 26b230593edd243fff57c3549f546c284c66179d3f50e2f8c3954eb1db1514f0
source_summary_hash: 526d1e7788e30c26186ddd7c1061268e5e4e5ccb14a7e400dd48bea16fb3a9d4
generated_at: '2026-11-13T15:45:20+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'We compile 2,556 multiple-choice questions and responses from two
  large cross-national surveys:'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 0fd778d446269629d4a7f28b89fa2ef127e8080740d1cf43d370be4f2f74764c
---

# Measuring How Language Models Represent Subjective Global Opinions

The report introduces GlobalOpinionQA, combining 2,203 questions from Pew Global Attitudes surveys and 353 from Wave 7 of the World Values Survey, and evaluates one dialogue model trained with RLHF and Constitutional AI by comparing predicted option probabilities with national respondent distributions using one minus the Jensen–Shannon distance, averaged across questions, under default prompts, specified national perspectives, and prompts in Chinese, Russian, and Turkish. Default responses were closer to opinions in the United States, Canada, Australia, and some European and South American countries; specifying a national perspective improved overall similarity but could amplify stereotypes, as a Russian-perspective prompt produced a 73.9% probability of calling premarital sex morally unacceptable versus about 31% among Russian respondents, while using a target language did not necessarily produce responses closest to its corresponding population. Shuffling answer options did not substantially change the main findings, and translations underwent benchmark tests and sampled native-speaker checks, but the study covered only one model and national aggregates obscured internal differences, so the findings do not establish cultural understanding or justify replacing real opinion surveys.

## Practical use

The dataset, distribution-comparison metric, and three prompting conditions provide reusable tools for auditing which populations a model's subjective judgments resemble and whether national-role prompts amplify stereotypes. They also offer a research reference for evaluating multilingual training and more diverse feedback.

## Evidence and limitations

Surveys designed for humans have limited construct validity for model evaluation, the questions emphasize politics, policy, and regional or national issues, and public opinion changes over time. Translation quality was checked only through benchmarks and sampling, no causal link was established between English training data and the observed biases, and proposed improvements such as multilingual data or diverse feedback were not systematically validated.

[Source](https://arxiv.org/pdf/2306.16388)
