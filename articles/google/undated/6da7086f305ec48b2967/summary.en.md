---
article_id: 6da7086f305ec48b2967
source_content_hash: 187dfaec6830909e552ec83c1d2b90196645455fe008d986b85342d653248bb5
source_summary_hash: 60e50dd764a6078ccaacee8f395399704393eef9b5c07f9ee9de3283715711b9
generated_at: '2026-11-16T15:51:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We found that Gemini 3 Pro did not reach any of our FSF CCLs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: 8baf1b2b902fcdf9aafd500131280b99f848163e16bd6f3b512f4cc54f6ec4e3
---

# Gemini 3 Pro Frontier Safety Framework Report

Google DeepMind conducted a structured risk evaluation of Gemini 3 Pro under FSF v3, which sets Critical Capability Levels (CCLs) across CBRN, cybersecurity, ML R&D, and harmful manipulation, with misalignment as an exploratory domain. The process included risk identification, threat modeling, early-warning evaluations, and external safety testing. Gemini 3 Pro did not reach any FSF CCL and was judged deployable: CBRN Uplift Level 1 not reached (accurate but non-actionable information); cybersecurity Uplift Level 1 not reached but an alert threshold triggered — the "key skills" benchmark v1 solve rate rose from 6/12 for Gemini 2.5 to 11/12, while new v2 end-to-end problems were 0/13; harmful manipulation Level 1 (exploratory) not reached, with a 610-participant Prolific behavioral study showing statistically significant manipulation effectiveness versus a non-AI baseline but no significant difference from Gemini 2.5 Pro; RE-Bench aggregate scores far below the alert threshold; misalignment indicators low (situational awareness 3/11, scheming 1/4). Precautionary deployment mitigations continue in cybersecurity and CBRN. Appendices note automated sandbagging checks in evaluation environments (no instances found) and signs of evaluation awareness during training.

## Practical use

Offers concrete methodology and threshold logic for frontier model safety evaluations, including CBRN multiple-choice/open-ended/red-team and wet-lab trial designs, CTF benchmark setups (v1 and v2), human-subject manipulation studies with controls and ethics approval, RE-Bench configurations, and chain-of-thought legibility metrics — useful for comparing labs' frameworks or building evaluation pipelines.

## Evidence and limitations

Conclusions rest on Google DeepMind's self-reported internal evaluations and external tester results, with most external testing done on versions similar to but preceding the final model; CBRN wet-lab results came from older Gemini models and are preliminary. Harmful manipulation and misalignment methods are early-stage with no clear risk-acceptance criteria, the cybersecurity evaluation gave Gemini 3 Pro more attempts, longer step limits, and more tools (making cross-generation comparison not strictly like-for-like), and uncertainty in threat modeling and evaluations is high.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf)
