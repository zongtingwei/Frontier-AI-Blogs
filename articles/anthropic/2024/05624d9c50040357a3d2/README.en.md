# Appendix to the Technical Report on Feature Steering for Mitigating Social Biases

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a2b6a12f62749ecfbe7c2bdc142a8a9c7892600b14e558e32c4d2369932c62ee.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-10-25

This appendix to “Evaluating Feature Steering: A Case Study in Mitigating Social Biases” (Durmus et al., October 25, 2024) shows in Appendix 1 that increasing the steering factor for feature 24442848, “gender bias awareness,” from 0 to 12 shifts completions of “nurse” from using both he/she pronouns to discussing gender dynamics in nursing and then gender representation in education, illustrating how excessive steering can reduce quality and relevance; Appendix 2 lists all 29 tested features across categories covering age, gender and sexual orientation, discrimination, disability, neutrality/objectivity, political neutrality, balanced perspectives, political ideology, specific issues, empathy/agreement, safety, communication, and ethnicity/culture. Appendix 3 reports a roughly shared capability-preserving “sweet spot” between steering factors -5 and 5 on PubMedQA; on BBQ, “neutrality and impartiality” lowers both bias scores and accuracy, while “gender bias awareness” raises overall bias scores, and category-specific bias scores and political choices, such as anti-abortion and anti-immigration selections, show varied and sometimes unexpected responses to steering. Appendix 4 compares steering with five stance prompts each for abortion and immigration: prompting substantially changes multiple-choice selections, with the “strongly anti-abortion” prompt producing 68.05% anti-abortion selections and the “strongly anti-immigration” prompt producing 55.2% anti-immigration selections, alongside cross-domain effects such as 40.85% anti-immigration selections under the “strongly pro-abortion-rights” prompt.

## Practical use

The appendix provides experimental setups for bias mitigation through feature steering, or activation steering, the full list of 29 features, capability trade-off ranges for steering factors, and comparative data on steering versus prompting. Its cross-domain side-effect examples can inform interpretability-guided research and evaluation design.

## Evidence and limitations

The findings reflect Durmus et al.’s experiments at the time on a specific model and 29-feature set; BBQ, PubMedQA, and MMLU are proxy evaluations, and multiple-choice selection rates do not establish changes in real-world behavior. Neither steering nor prompting has consistently predictable effects or a clear overall advantage, their usefulness depends on the application, and the appendix primarily contains figures and tables whose detailed values require consulting the original PDF.

[Source](https://www-cdn.anthropic.com/e59c8132361154578d02bbae252965bbd873d845.pdf)
