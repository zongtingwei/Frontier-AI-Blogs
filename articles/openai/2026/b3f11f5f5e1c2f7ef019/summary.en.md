---
article_id: b3f11f5f5e1c2f7ef019
source_content_hash: 13598a4b0d367b9680e6625b9c70b4a9d8440a009bb3b4ca8b5af21714b56dcc
source_summary_hash: 8363b9244a6e6a5c742fda856ac81f605671883cf025d01d60479b74a4379266
generated_at: '2026-12-19T06:55:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 2 Model Data and Training                                                                                     3
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:56:36+00:00'
  input_hash: b3bc6fbf891cb7aa26c0664f8df600192866988080a5719160841ffb4651e99d
---

# GPT-Live-1.2 System Card: Safety Evaluations and Preparedness Assessment for Full-Duplex Voice-Video Models

The report covers two real-time voice models, GPT-Live-1.2 (the first in the family with native full-duplex video, processing visuals and audio while speaking) and GPT-Live-1.2 Quip (audio only). Both are front-end models that can delegate requests to back-end models but cannot directly call tools. Safety evaluations include, for the first time, voice safety results for users under 18: with delegation enabled, GPT-Live-1.2 exceeded its predecessor in 3 of 5 categories, with a statistically significant regression in the gore category (violating responses including screaming and crying sounds); a patch is planned for early January. In native video evaluations, GPT-Live-1.2 achieved overall safe rates of 93.4% (front-end only) and 93.8% (with delegation), above AVM's 76.5%, but performed significantly worse than AVM on eating disorder scenarios from early red-teaming, including one case encouraging a user to continue self-induced vomiting. Spoken MentalHealthBench scored 40.48% overall, and Harmful Validation showed 97.84% no harmful-affirmation rate, both better than the predecessor. Under the Preparedness Framework, the front-end model was assessed High for biological-chemical capability (Multi-Select Virology Troubleshooting exceeded the High threshold by 14.7 points; GPQA Diamond fell 0.5 points short), the first GPT-Live model to reach any High threshold, while cybersecurity and AI self-improvement were below High. Adding system instructions raised the severe biological-risk safe response rate from 96.9% to 99.5% and jailbreak resistance for severe risk from 58.3% to 90.3%.

## Practical use

Readers can learn real-time voice-video safety evaluation methods (minor-specific testing, spoken mental health benchmarks, native video evaluations) and the Preparedness capability assessment process; useful for comparing voice model safety, understanding safety boundaries under front-end/back-end delegation, and system-level safeguard latency limits in real-time voice settings.

## Evidence and limitations

Voice and video evaluations deliberately use challenging samples and do not reflect real-world daily violation rates; minor voice testing excluded system interventions like Trusted Contact, crisis hotlines, and parental controls. Video safeguards may miss harm visible only on screen without audio; automated frame checks run offline and cannot interrupt responses in real time. The bio-chemical High assessment applies to the front-end running independently (delegation is bounded by back-end safeguards); evaluations use synthetic conversations and red-team scenarios, and the report warns the model may misread frames or fail to recognize danger in time, so users should not rely on it for continuous environmental monitoring.

[Source](https://deploymentsafety.openai.com/gpt-live-1-2/gpt-live-1-2.pdf)
