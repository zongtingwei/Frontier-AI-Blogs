# Recursively Summarizing Books with Human Feedback

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/3864112dae48b2ef4adb134e813301282f19f9debe58e769a94ca781349d4dc3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-09-27

This report combines recursive task decomposition with human feedback to summarize entire narrative books: a fixed algorithm splits the book into chunks forming a summary task tree, labelers write demonstration summaries for leaf nodes (behavior cloning, BC), outputs are compared to train a reward model, and GPT-3 (6B and 175B, 2048-token context) is fine-tuned with reinforcement learning. At inference, the model summarizes recursively layer by layer, with trees typically reaching height 3, averaging about 200 leaf nodes, and compressing 5-10x per layer. On 40 held-out books published in 2020, the 175B RL model scored significantly better than the 175B BC baseline but still clearly below human summaries, with about 5% of summaries scoring 6/7 on a Likert scale near human level; on the BookSum dataset the 175B model beat non-oracle baselines by 3-4 ROUGE points and all baselines including the extractive oracle on BERTScore (0.1821 vs 0.082); zero-shot UnifiedQA using summaries as input achieved competitive results on NarrativeQA. Training on only the first subtree generalized reasonably to the full-book task, and comparison data showed significantly better marginal efficiency than demonstrations beyond 10k demonstrations (and was about 3x faster to collect). The report acknowledges summaries often read as event listings, lack coherence, confuse characters, rely on pretraining knowledge, and that full-book summary errors accumulate with depth; training higher-level nodes is harder, and the model should not be deployed where high summary accuracy is required.

## Practical use

Useful for understanding the full pipeline of training long-text summarization models via task decomposition plus human feedback, the curriculum design (first leaves / first subtree / full tree), RL vs. BC labeling-efficiency data, and concrete metrics on the BookSum and NarrativeQA benchmarks. The failure lessons in the appendix (e.g., full-tree training regression, ADS issues) and labeling guidelines are directly applicable to designing scalable oversight experiments.

## Evidence and limitations

Results reflect the settings at the time of the report: possible overlap between the narrative fiction training set and GPT-3 pretraining data, and BookSum overlap cannot be excluded. Summary quality relied on subjective 1-7 Likert human ratings by labelers who did not read the full book and only assessed local input quality; the model exhibits character confusion, omission of key plot points, and incorrect use of pretraining knowledge (e.g., Star Wars lore); NarrativeQA results depend on a large QA model and are less efficient than prior methods; no end-to-end single model was trained, and the report explicitly states the model is unsuited for deployment requiring high accuracy.

[Source](https://arxiv.org/pdf/2109.10862)
