# OpenAI Technical Report on GPT-2's Staged Release and Social Impacts: August 2019, 774M Model

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/493ec0999766ff064d1caf564dac37b9e8257e511ec4b95512753b16eb13e0b5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report documents OpenAI's staged release of GPT-2's 124M, 355M, 774M, and 1.5B parameter variants: 124M was released in February 2019, 355M and output datasets from all model sizes in May, and 774M alongside this report, while release of 1.5B remained under consideration; monitoring public forums and consulting security experts and government agencies found no evidence of direct GPT-2 misuse, only discussions showing limited technical capability, and noncommercial agreements with Cornell University, Middlebury CTEC, the University of Oregon, and the University of Texas at Austin supported research on misuse, detection, and bias. Its TF-IDF logistic-regression detection baseline achieved 88% accuracy on 124M outputs and 74% on 1.5B outputs at temperature 1, versus 97% to 93% with Top-K=40, falling to 76% after adversarial finetuning on Amazon reviews; Cornell's human evaluation rated approximately 66% of cherry-picked 355M samples and 75% of 774M and 1.5B samples as credible, the latter comparable to genuine New York Times articles. Exploratory bias tests identified associations between 'criminal' and men, 'God' and Christianity, suspects and 'white/Black,' and preferences for English and Latin script, with probing examples in the appendix; the report recommends release decision frameworks that weigh tradeoffs, distributed risk-analysis infrastructure including a model-sharing agreement template, and communication channels across organizations.

## Practical use

The report provides a historical case study of responsible model release through its decision record on staged access, partner agreements, and threat assessment. Its detection results, three categories of detection methods—simple classifiers, zero-shot detection, and finetuned detection—and bias probes provide research baselines, while Appendix A offers a reference for interinstitutional model-access agreements.

## Evidence and limitations

Threat assessment relied on public-channel monitoring from February to August 2019, could not cover state actors, and withheld monitoring methods to limit adversarial adaptation; detection depended on sampling settings such as Top-K=40, could weaken under advanced generation strategies such as nucleus sampling, did not exceed 99%, and assumed limited adversarial capability, while human credibility ratings used cherry-picked rather than random outputs. Bias analysis was preliminary, lacked standardized metrics, and covered only gender, race, religion, and language; beneficial applications were mostly third-party projects or proofs of concept, including a medical question-answering system explicitly described by its authors as nonproduction, and the report captures only OpenAI's release judgment at that time, excluding later decisions such as the 1.5B release.

[Source](https://cdn.openai.com/GPT_2_August_Report.pdf)
