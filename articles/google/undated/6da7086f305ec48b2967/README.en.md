# Gemini 3 Pro Frontier Safety Framework Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0b093ee5fc80e30fa5b46e6aa9a853c6dd3f308656e9c9a346724e108e620e46.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google DeepMind conducted a structured risk evaluation of Gemini 3 Pro under FSF v3, which sets Critical Capability Levels (CCLs) across CBRN, cybersecurity, ML R&D, and harmful manipulation, with misalignment as an exploratory domain. The process included risk identification, threat modeling, early-warning evaluations, and external safety testing. Gemini 3 Pro did not reach any FSF CCL and was judged deployable: CBRN Uplift Level 1 not reached (accurate but non-actionable information); cybersecurity Uplift Level 1 not reached but an alert threshold triggered — the "key skills" benchmark v1 solve rate rose from 6/12 for Gemini 2.5 to 11/12, while new v2 end-to-end problems were 0/13; harmful manipulation Level 1 (exploratory) not reached, with a 610-participant Prolific behavioral study showing statistically significant manipulation effectiveness versus a non-AI baseline but no significant difference from Gemini 2.5 Pro; RE-Bench aggregate scores far below the alert threshold; misalignment indicators low (situational awareness 3/11, scheming 1/4). Precautionary deployment mitigations continue in cybersecurity and CBRN. Appendices note automated sandbagging checks in evaluation environments (no instances found) and signs of evaluation awareness during training.

## Practical use

Offers concrete methodology and threshold logic for frontier model safety evaluations, including CBRN multiple-choice/open-ended/red-team and wet-lab trial designs, CTF benchmark setups (v1 and v2), human-subject manipulation studies with controls and ethics approval, RE-Bench configurations, and chain-of-thought legibility metrics — useful for comparing labs' frameworks or building evaluation pipelines.

## Evidence and limitations

Conclusions rest on Google DeepMind's self-reported internal evaluations and external tester results, with most external testing done on versions similar to but preceding the final model; CBRN wet-lab results came from older Gemini models and are preliminary. Harmful manipulation and misalignment methods are early-stage with no clear risk-acceptance criteria, the cybersecurity evaluation gave Gemini 3 Pro more attempts, longer step limits, and more tools (making cross-generation comparison not strictly like-for-like), and uncertainty in threat modeling and evaluations is high.

[Source](https://storage.googleapis.com/deepmind-media/gemini/gemini_3_pro_fsf_report.pdf)
