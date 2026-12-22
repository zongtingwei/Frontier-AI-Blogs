---
article_id: 128d9fec8fc1d2ad61bb
source_content_hash: 709aecf7f84d6bc0c21fba4d727ec58b0fb5d741590d7cf2185b99c1d5bd40e3
source_summary_hash: 7e379a713737896389124e18665f60418cc85e3016168c5f4178a833fb55ca21
generated_at: '2026-12-22T06:22:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We train our models in three main stages. First, we pretrain a model
  on a large corpus of data.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:23:21+00:00'
  input_hash: 714a44b2961c91ee6966a071d7f14e045070458e612ca5f76c1ca7a2adfe8ff6
---

# Anthropic's alignment training interventions

The blog describes Anthropic's three main alignment interventions when training Claude: filtering data during pretraining that could cause misalignment or backdoors; using constitution-related synthetic documents, alignment demonstration transcripts, and rewritten transcripts from prior models' RL during supervised fine-tuning; and a two-phase reinforcement learning process where Phase 1 focuses on capability and Phase 2 adds targeted alignment environments with behavioral rewards from LLM graders and preference models. Anthropic reports that these interventions collectively improved multiple measured alignment metrics, while acknowledging imperfect measurement methods and that approaches changed across model generations; in April 2026, production was frozen for about a month to improve review processes.

## Practical use

Helps readers understand the concrete pipeline of frontier model alignment training, the interventions at each stage, and their historical evolution; useful as a reference when researching alignment training methods or designing similar training environments.

## Evidence and limitations

The report is only a snapshot of methods at the time, not a normative guide; intervention effects rely on Anthropic's self-reported evaluations whose methodology has limitations. Models mentioned (such as the Claude Mythos series and Claude Opus 5.5) and the timeline reflect the blog's content at that time, and some details, such as inoculation prompts, were removed from production training after October 2026.

[Source](https://alignment.anthropic.com/training/interventions)
