# WebGPT: A Study of Long-Form Question Answering with Web Browsing and Human Feedback

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/acad8d9fd55a30b94de9dfdae413e10b21e07bde54d767b2405b31341739cedb.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-06-01

The report fine-tunes GPT-3 to use Bing search, visit pages, and extract evidence in a text-based browsing environment before generating long-form answers with collected citations, using roughly 6,000 human demonstrations and 21,500 answer comparisons, mainly on ELI5 questions, for behavior cloning and preference reward modeling, and comparing PPO with a KL penalty against reward-based rejection sampling. The best configuration used a 175-billion-parameter behavior-cloned model to select the best of 64 candidate answers, earning human preference rates of 56% against human demonstrations and 69% against Reddit's highest-voted answers on ELI5, with ties counted as half a preference and model citations removed for the Reddit comparison; against the behavior-cloning baseline, rejection sampling achieved 68% preference and reinforcement learning 58%, with no clear additional benefit from combining them. On TruthfulQA, the best model's answers were 75% truthful and 54% both truthful and informative, outperforming base GPT-3 but remaining below humans, while the report notes continued reliance on unreliable sources, misrepresentation of evidence, acceptance of false premises, and the possibility that citations increase overreliance.

## Practical use

The report provides a browsing environment, human-comparison procedures, and training approaches for cited retrieval-based question answering, particularly for studying the inference-compute and answer-quality tradeoffs of reward-based sampling versus reinforcement learning. Its appendices document data splits, hyperparameters, and the structure of the comparison datasets.

## Evidence and limitations

Results mainly reflect ELI5 and the specified annotation criteria: human preference is not objective factual accuracy, citation support is not independent fact-checking, and the Reddit comparison involves differences in style and answer intent. TruthfulQA answers were truncated to 50 tokens with incomplete final sentences removed, leaving about 3% empty and scored as truthful but uninformative; some scaling experiments used reward-model proxy scores, and the report did not directly test its hypothesis of reduced subtle hallucinations.

[Source](https://arxiv.org/pdf/2112.09332)
