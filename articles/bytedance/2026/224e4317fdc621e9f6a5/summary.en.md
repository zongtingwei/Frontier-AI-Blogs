---
article_id: 224e4317fdc621e9f6a5
source_content_hash: 728bcd65690692433e6b6280390317fe26f299924519b93befa40ac37d039caa
source_summary_hash: fec78409bb9eb84336169991fbe5f492ce171ed4b92432f2871a9dfbda2dc59e
generated_at: '2026-12-16T12:53:51+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: End-to-end human evaluation shows that, compared with cascaded models,
  SeedRealtime reduces audio-visual conversational pacing issues by half
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:51+00:00'
  input_hash: b89a06e869ef43cb28ae989e248ed67f97c1000c9bb2c9a5a2a42ddab6dbf4c9
---

# SeedRealtime Native Audio-Visual Full-Duplex Interaction Model

The blog launched SeedRealtime, using a unified end-to-end architecture to fuse audio, video, and text so perception, understanding, decision-making, and expression run in parallel over continuous audio-visual streams. Official demonstrations covered multi-person identity and voice matching, context-aware menu translation, proactive reminders when exhibits appeared, espresso-making corrections, and turn-taking amid noise with tool calls. End-to-end human evaluation reportedly found half as many audio-visual conversational pacing problems as cascaded models and a significantly higher likelihood of completing a conversation smoothly and fully.

## Practical use

This explains a full-duplex design that does not delegate turn-taking to an external VAD and shows how joint visual disambiguation, continuous scene monitoring, and proactive responses could support tours, learning, and real-time assistance.

## Evidence and limitations

The reported halving and other evaluation claims are official human-evaluation results without sample sizes, baseline details, or statistical intervals. The seven scenarios are official demonstrations and do not establish general reliability in complex multi-person settings; full rollout reflects the announcement date.

[Source](https://seed.bytedance.com/en/blog/seedrealtime-audio-visual-full-duplex-llm-released-toward-omni-modal-natural-interaction)
