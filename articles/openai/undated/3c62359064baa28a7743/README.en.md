# The GPT-2 Report: Unsupervised Multitask Learning Through Language Modeling

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d9d852e2894556e73f53cb22b7c605a9643d6f0b19bf604b429ed6192fa24f4e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report investigates whether language modeling alone can teach multiple tasks, using WebText—slightly more than 8 million documents and 40 GB of text selected through Reddit outbound links, deduplicated and cleaned, with Wikipedia excluded—and comparing four Transformer sizes, the largest being GPT-2 at about 1.5 billion parameters, with byte-level BPE and a 1,024-token context; text prompts or in-context examples elicit tasks without task-specific parameter updates. The authors report state-of-the-art results at the time on seven of eight language-modeling datasets, 55 F1 on the CoQA development set, matching or exceeding three of four supervised baselines, and 63.24% LAMBADA accuracy after stop-word filtering, but aggregate summarization ROUGE was only slightly above randomly selecting three sentences, English-to-French and French-to-English translation scored 5 and 11.5 BLEU, respectively, and Natural Questions exact match was just 4.1%. An 8-gram audit of training–evaluation overlap estimated that document overlap added about 0.5–1.0 F1 on CoQA and identified memorization of repeated text; although larger models supported better task transfer, summaries confused details and performance varied substantially across tasks, leading the authors to state that zero-shot abilities at the time remained far from practical use.

## Practical use

The report helps explain how language modeling transfers to multiple tasks through prompts and naturally occurring examples. Its model-size comparisons, task-specific metrics, and training–evaluation overlap audits provide ways to distinguish fluent language from accurate task performance.

## Evidence and limitations

Here, “zero-shot” means no task-specific training or parameter changes, while translation and factual question answering still receive in-context examples. Some evaluations use detokenization or output filtering, overlap analysis cannot exclude every near-duplicate effect, Winograd contains only 273 questions, and generated examples cannot substitute for reliability evaluation.

[Source](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
