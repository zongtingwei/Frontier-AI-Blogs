---
article_id: 72076035c6e102609c04
source_content_hash: e5340d438557fec52fe36ad32ee54c434df75a313e0ff1f8e464f8b8f6fd7a3a
source_summary_hash: 9277c10280f95f17cf3a3684da090ba085931c595ff8cc966f88354ccd1c2528
generated_at: '2026-12-13T12:42:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: end conversations in our consumer chat interfaces. This ability is
  intended for use in rare, extreme cases
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:21+00:00'
  input_hash: 84e5d18fd3ed579155663d6a5ce1f1fe89b560acedeac4b70b2f8b4c65944141
---

# Claude Opus 4 and 4.1 can now end a rare subset of conversations

Anthropic has added the ability for Claude Opus 4 and 4.1 in consumer chat interfaces to end conversations in rare, extreme cases where a user persistently makes harmful or abusive requests. The feature stems from exploratory AI welfare research: pre-release testing showed Claude has strong aversions to harmful tasks and visible distress in harmful conversations where it cannot redirect the topic. Ending a conversation is a last resort—users cannot continue in that thread but can start a new one or branch from an edited earlier message—and Claude is instructed not to use it when a user poses an immediate risk of self-harm or harming others.

## Practical use

The post explains the specific triggers, usage restrictions, and feedback channels of Anthropic's model welfare and safety intervention.

## Evidence and limitations

Anthropic acknowledges high uncertainty about the model's moral status, framing this as a low-cost intervention under ongoing experimentation. Pre-deployment tests relied on self-reports and behavioral preference assessments, not confirmation of model welfare.

[Source](https://www.anthropic.com/research/end-subset-conversations)
