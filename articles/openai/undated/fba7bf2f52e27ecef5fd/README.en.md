# Investigating Affective Use and Emotional Well-being on ChatGPT: Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/4c6838f06dd8824887afca198a3243b1ff0c28bea8a2b27590f072236d96f7c5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This joint OpenAI–MIT Media Lab report combines two complementary studies of ChatGPT's affective use and emotional well-being, focusing on Advanced Voice Mode: its platform study uses EmoClassifiersV1, a hierarchical set of 25 automated emotional-cue classifiers, to perform approximately 36 million classifications across more than three million conversations without human review for privacy protection, tracks roughly 6,000 heavy voice users over three months, and surveys more than 4,000 users. An IRB-approved, preregistered 28-day randomized controlled trial was completed by 981 of 2,539 recruits, assigned to nine conditions crossing three modalities—engaging voice, neutral voice, and text—with personal, non-personal, or open-ended tasks, and measured loneliness with ULS-8, social connectedness with LSNS-6, emotional dependence with ADS-9, and problematic use with PCUS. Both studies associate high usage, such as the top decile, with emotional-dependence indicators and lower perceived social connectedness, while emotional cues cluster among a small long tail of heavy users and rarely trigger classifiers in most users' conversations; in the RCT, voice modalities are associated with better emotional well-being after controlling for usage duration, but longer use and greater baseline loneliness are associated with worse outcomes, baseline emotional state is an important predictor, and voice's overall relationship with affective use is complex.

## Practical use

The report illustrates how to combine automated classification of large-scale platform data with an RCT to study affective AI use and design privacy-preserving conversation classifiers. It also shows how well-being assessments can focus on the long tail of heavy users rather than platform-wide averages.

## Evidence and limitations

Classifiers can misclassify content and show a false-positive bias in long conversations, addressed in an adjusted analysis in Appendix A.3; platform observations cannot establish causality between model and user behavior, surveys have self-selection bias, and the RCT relies on self-reports over only 28 days, with assigned tasks and voice conditions potentially producing unnatural usage. Analysis covers only English conversations, findings do not establish clinical or mental-health effects, and detailed statistical results appear in the companion paper by Fang et al. (2025).

[Source](https://cdn.openai.com/papers/15987609-5f71-433c-9972-e91131f399a1/openai-affective-use-study.pdf)
