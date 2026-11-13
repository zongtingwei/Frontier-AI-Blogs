---
article_id: fba7bf2f52e27ecef5fd
source_content_hash: cc1243bfb189a1b4b1ba0281f650b359a136a2b5a1139a2ca1ca9632295782ef
source_summary_hash: bfa123e3000c0d8e1b66107381d193d5990921a395653a9d333df39fddf619ef
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we investigate the extent to which interactions with ChatGPT (with
  a focus on Advanced Voice
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: f78ea8e5dd0cc68f0262bfa002aad5787c5c6f5fcbebf030f415c02d579a462b
---

# Investigating Affective Use and Emotional Well-being on ChatGPT: Technical Report

This joint OpenAI–MIT Media Lab report combines two complementary studies of ChatGPT's affective use and emotional well-being, focusing on Advanced Voice Mode: its platform study uses EmoClassifiersV1, a hierarchical set of 25 automated emotional-cue classifiers, to perform approximately 36 million classifications across more than three million conversations without human review for privacy protection, tracks roughly 6,000 heavy voice users over three months, and surveys more than 4,000 users. An IRB-approved, preregistered 28-day randomized controlled trial was completed by 981 of 2,539 recruits, assigned to nine conditions crossing three modalities—engaging voice, neutral voice, and text—with personal, non-personal, or open-ended tasks, and measured loneliness with ULS-8, social connectedness with LSNS-6, emotional dependence with ADS-9, and problematic use with PCUS. Both studies associate high usage, such as the top decile, with emotional-dependence indicators and lower perceived social connectedness, while emotional cues cluster among a small long tail of heavy users and rarely trigger classifiers in most users' conversations; in the RCT, voice modalities are associated with better emotional well-being after controlling for usage duration, but longer use and greater baseline loneliness are associated with worse outcomes, baseline emotional state is an important predictor, and voice's overall relationship with affective use is complex.

## Practical use

The report illustrates how to combine automated classification of large-scale platform data with an RCT to study affective AI use and design privacy-preserving conversation classifiers. It also shows how well-being assessments can focus on the long tail of heavy users rather than platform-wide averages.

## Evidence and limitations

Classifiers can misclassify content and show a false-positive bias in long conversations, addressed in an adjusted analysis in Appendix A.3; platform observations cannot establish causality between model and user behavior, surveys have self-selection bias, and the RCT relies on self-reports over only 28 days, with assigned tasks and voice conditions potentially producing unnatural usage. Analysis covers only English conversations, findings do not establish clinical or mental-health effects, and detailed statistical results appear in the companion paper by Fang et al. (2025).

[Source](https://cdn.openai.com/papers/15987609-5f71-433c-9972-e91131f399a1/openai-affective-use-study.pdf)
