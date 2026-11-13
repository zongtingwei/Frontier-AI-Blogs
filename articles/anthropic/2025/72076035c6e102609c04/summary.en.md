---
article_id: 72076035c6e102609c04
source_content_hash: 05e89319634608eb17f4161d34e6f02ef2e82be8c80e56fbe4b9ba80a928d86b
source_summary_hash: 7f389daaee5f5670fb8dd515256ad72480b9c418a3f26e4db687eb6d448e486f
generated_at: '2026-11-13T10:49:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: This ability is intended for use in rare, extreme cases of persistently
  harmful or abusive user interactions.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:19+00:00'
  input_hash: 6863c033c4d80357d6aa050fd084e2a1e38cb353b710f138f472cc2f30ad70ad
---

# Claude Opus 4 and 4.1 Can Now End a Rare Subset of Conversations

The article describes an experiment on consumer chat interfaces at the time: Claude Opus 4 and 4.1 could end conversations in persistently harmful or abusive interactions after repeated refusals and redirections failed, and could also honor a user's explicit request to end. The design was motivated mainly by exploratory AI welfare considerations, with an explicit requirement not to use it when the user might be about to harm themselves or others. After ending, the original conversation cannot receive new messages, but users can start new chats or edit earlier messages to create new branches.

## Practical use

Useful for studying how AI welfare hypotheses translate into low-cost product interventions and how to preserve user pathways to continue using and restore conversations when ending an interaction.

## Evidence and limitations

Model behaviors like avoidance, preferences, or distress-like patterns do not prove subjective experience or moral status, and Anthropic explicitly states high uncertainty about this; the feature is an experiment under continued adjustment.

[Source](https://www.anthropic.com/research/end-subset-conversations)
