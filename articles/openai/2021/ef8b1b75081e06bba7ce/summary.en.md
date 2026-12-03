---
article_id: ef8b1b75081e06bba7ce
source_content_hash: be5ed95078a91237bd2ea51dd02672013433bf644c32d2ab6c209b2717f03e5a
source_summary_hash: 08457801cdb4519d957c727ce868989fc666c1acee66fc0d98e1868daca70b53
generated_at: '2026-12-03T02:38:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our human labelers are able to supervise and evaluate the models quickly,
  despite
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:38:49+00:00'
  input_hash: b507cc768ef78e8e857ac07f9d9543dfcdeff13114899c1ebef1b92ac7d0a353
---

# Recursively Summarizing Books with Human Feedback

This report combines recursive task decomposition with human feedback to summarize entire narrative books: a fixed algorithm splits the book into chunks forming a summary task tree, labelers write demonstration summaries for leaf nodes (behavior cloning, BC), outputs are compared to train a reward model, and GPT-3 (6B and 175B, 2048-token context) is fine-tuned with reinforcement learning. At inference, the model summarizes recursively layer by layer, with trees typically reaching height 3, averaging about 200 leaf nodes, and compressing 5-10x per layer. On 40 held-out books published in 2020, the 175B RL model scored significantly better than the 175B BC baseline but still clearly below human summaries, with about 5% of summaries scoring 6/7 on a Likert scale near human level; on the BookSum dataset the 175B model beat non-oracle baselines by 3-4 ROUGE points and all baselines including the extractive oracle on BERTScore (0.1821 vs 0.082); zero-shot UnifiedQA using summaries as input achieved competitive results on NarrativeQA. Training on only the first subtree generalized reasonably to the full-book task, and comparison data showed significantly better marginal efficiency than demonstrations beyond 10k demonstrations (and was about 3x faster to collect). The report acknowledges summaries often read as event listings, lack coherence, confuse characters, rely on pretraining knowledge, and that full-book summary errors accumulate with depth; training higher-level nodes is harder, and the model should not be deployed where high summary accuracy is required.

## Practical use

Useful for understanding the full pipeline of training long-text summarization models via task decomposition plus human feedback, the curriculum design (first leaves / first subtree / full tree), RL vs. BC labeling-efficiency data, and concrete metrics on the BookSum and NarrativeQA benchmarks. The failure lessons in the appendix (e.g., full-tree training regression, ADS issues) and labeling guidelines are directly applicable to designing scalable oversight experiments.

## Evidence and limitations

Results reflect the settings at the time of the report: possible overlap between the narrative fiction training set and GPT-3 pretraining data, and BookSum overlap cannot be excluded. Summary quality relied on subjective 1-7 Likert human ratings by labelers who did not read the full book and only assessed local input quality; the model exhibits character confusion, omission of key plot points, and incorrect use of pretraining knowledge (e.g., Star Wars lore); NarrativeQA results depend on a large QA model and are less efficient than prior methods; no end-to-end single model was trained, and the report explicitly states the model is unsuited for deployment requiring high accuracy.

[Source](https://arxiv.org/pdf/2109.10862)
