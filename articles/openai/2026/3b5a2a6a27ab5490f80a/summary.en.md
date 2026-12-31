---
article_id: 3b5a2a6a27ab5490f80a
source_content_hash: 74343abb7238ff5e3b6caf57c6b581cef948382b7e2d1851b21820e0261344ef
source_summary_hash: 781dcf6ae54f4ee10f925a475a5851937084729757224c62ceade3fad25a3d25
generated_at: '2026-12-31T05:26:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: clinics using Andi have reduced phone waits from 40 to 50 minutes to
  10 minutes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:51+00:00'
  input_hash: 3cab6d3119f0b5821a05aea69ce176ddf4ade3f38e677b448e268735c9ffdb53
---

# Anima helps clinics cut call waits by 75% with GPT-6 and GPT-Live

The blog describes how Anima's platform uses OpenAI models across medical workflows: the AI receptionist Andi, built on GPT-Live, answers calls guided by a policy engine and GPT-5.4 mini through clinically approved triage flows; the Documents product uses GPT-6 to extract file information, match patients, and generate clinical coding; and the Scribe product uses GPT 5.6 Luna to turn consultation recordings into structured medical records and referral letter drafts. Anima reports phone waits fell from 40–50 minutes to about 10 minutes, document processing rose from ~15 to 30–45 files per hour, and median case resolution time is about 3.5 hours.

## Practical use

It shows how voice reception, document processing, and medical record drafting are implemented in healthcare, including using in-context learning to adapt to each clinic's coding habits and deterministic policy engines to constrain conversations—a useful reference case for medical AI product design.

## Evidence and limitations

All figures (75% wait reduction, 2–3x document throughput, 86% patient willingness to reuse, median 3.5-hour resolution) are Anima's self-reported results, not independently verified, and the blog does not describe measurement methods or coverage. It is a company case study and does not constitute evidence of therapeutic or clinical effect.

[Source](https://openai.com/index/anima)
