---
article_id: 2b4f670aa5138d617d3b
source_content_hash: e3fc3bd379323570ebc37aa1b0aac696c3874604e1a72cd62f6146f1f4a86143
source_summary_hash: 8f703988d1ec8c6967f12d23c4dad2d679d4c801913835d817becf613ea8bc06
generated_at: '2026-12-03T02:38:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our 1.3B human feedback model significantly outperforming a supervised
  model 10× its size
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:38:51+00:00'
  input_hash: 60b2d042b966dad9c98b63cafb2ce8cb15ecca970bc3938561bf33742235b0d7
---

# Learning to Summarize from Human Feedback: Training GPT-3 with a Reward Model and PPO

This report proposes training summarization models with human preference feedback: supervised fine-tuning of GPT-3-style Transformers (1.3B and 6.7B parameters) on a filtered Reddit TL;DR dataset (~123k posts, summaries capped at 24–48 tokens), collecting 64,832 pairwise summary comparisons to train a reward model, then optimizing the policy with PPO using the reward model plus a KL penalty against the supervised baseline. The 1.3B human-feedback model significantly outperformed a supervised model 10x its size (preference rates over reference summaries of 61% vs 43%), the 6.7B model scored higher, and both were judged better than the human reference summaries in the dataset; after length control the 6.7B model still beat references ~65% of the time. The Reddit-trained model transferred to CNN/DM without news fine-tuning, approaching reference quality. The report also found that continued reward model optimization overfits and eventually becomes anti-correlated with human preferences; the reward model predicts human preferences better than ROUGE or log probability; reward model accuracy improves ~1.1% per doubling of data and ~1.8% per doubling of model size; and labeler–researcher agreement was 77%±2%, above the 73%±4% inter-researcher agreement.

## Practical use

Useful for understanding the early complete RLHF-for-text-generation pipeline, including batch preference data collection, reward model training, PPO with KL penalty implementation details, labeler quality control, dataset composition, and analyses of failure modes like reward overoptimization and length bias; the released 64k comparison dataset supports replication and follow-up research.

## Evidence and limitations

The report itself notes high costs: RL fine-tuning of the 6.7B model took ~320 GPU-days and data collection thousands of labeler-hours, and no equally large set of high-quality human demonstrations was collected as a supervised baseline, so the supervised comparison may not be fully fair. About two-thirds of the TL;DR data concerns relationship topics (narrow domain); labelers were mostly white and American; the reward model is biased toward shorter summaries; Reddit content contains offensive or biased material, so models may generate biased summaries and the report recommends studying potential harms before deployment.

[Source](https://arxiv.org/pdf/2009.01325)
