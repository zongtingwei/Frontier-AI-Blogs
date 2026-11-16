# A Mechanism-Based Approach to Mitigating Harms from Persuasive Generative AI

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/05c231a18fefd03fd015c892e97747b6482bb849125a337fd345ead07902a3d8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-04-24

A report from Google DeepMind and collaborators on harms from persuasive generative AI. It distinguishes rational persuasion (based on facts and reasoned argument) from manipulative outputs (exploiting cognitive biases, heuristics, or distorted information), and maps AI persuasion harms across economic, physical, environmental, psychological, sociocultural, political, privacy, and autonomy categories, splitting them into outcome harms and process harms. Since existing mitigations mostly target outcomes, the report catalogs mechanisms enabling harmful persuasion—trust and rapport, anthropomorphism, personalization, deception and opacity, manipulation tactics (fearmongering, gaslighting, scapegoating), and choice-environment alteration—ranked by process-harm risk (deception and manipulation tactics highest, personalization lowest), and reviews mitigations including evaluation and monitoring such as red-teaming, prompting for non-manipulative text, manipulation-classification prompts, fine-tuned LLM manipulation classifiers (Jigsaw has built classifiers for tactics like fearmongering), RLHF with scalable oversight, and interpretability.

## Practical use

Gives model developers and deployers a framework for assessing their models' persuasion and manipulation potential: use the mechanism-to-feature mapping to identify risk points, set mitigation priorities by risk ranking, and design process-harm safeguards drawing on concrete mitigations like evaluations, classifiers, and RLHF.

## Evidence and limitations

The report covers text-based generative AI in direct human-AI interaction or AI-augmented human-to-human persuasion, and its mechanism list is not exhaustive. Most mitigations are early-stage: prompting is brittle, zero/few-shot safety classifiers are easily exploited, interpretability work is mostly on small models, RLHF carries Waluigi-effect risk and evaluators may miss unconscious manipulation; the risk ranking is explicitly not a precise science, and harm examples and cited evidence are illustrative rather than experimentally validated.

[Source](https://arxiv.org/pdf/2404.15058)
