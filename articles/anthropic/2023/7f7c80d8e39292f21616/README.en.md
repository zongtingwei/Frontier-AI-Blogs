# Comparing Specific and General Principles for Constitutional AI

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/c7032c9efe26a2999efd333b9a99995d327d8e4e75705b8d715e1fb6dda854e5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-10-20

The report compares specific principles addressing power-seeking, self-preservation, self-replication, risk preferences, and expressions of self-identity with several formulations of a general principle of being beneficial to humanity: researchers generate questions and paired answers, use a feedback model to assign principle-based preference labels, and train preference models, with the general-principle approach using 97,706 comparisons, primarily answers from a 6.4B model and feedback from a 175B model. Evaluations across nine trait datasets, 500 harmlessness comparisons, and 438 combined helpfulness, honesty, and harmlessness questions show that the 175B general-principle preference model approaches specialized models on several traits and exceeds the HH-RLHF preference model at identifying conventional harmful expressions, but performs less well on self-identity, with a substantial jump in trait identification from 52B to 175B. Starting from the same partially trained helpfulness model, researchers run 500 reinforcement-learning steps for each of three reward schemes and evaluate them using crowdsourced dialogue preferences and model scores; the general-principle scheme incorporating human helpfulness feedback approaches conventional RL-CAI in helpfulness and harmlessness while expressing fewer tendencies such as power-seeking, whereas the scheme whose reward model lacks helpfulness data increasingly evades questions after about 250 steps, showing that principle generalization must also preserve usefulness.

## Practical use

The experiments inform choices about principle specificity, preference data, and reward combinations in Constitutional AI: specific principles support fine control, while general principles allow tests of generalization across traits. Evaluation should examine both harmful outputs and the cost of evading legitimate questions.

## Evidence and limitations

The findings concern the tested models, textual expressions, and evaluation distributions; they neither demonstrate corresponding desires nor establish that suppressing surface expressions removes hidden goals or risks from real actions, and interpretation of general principles remains dependent on models and pretraining data, with fairness and cultural bias unresolved. Crowdsourced harmlessness Elo penalizes evasion whereas model-predicted absolute harmfulness scores may reward it, so the two measures are not interchangeable; some yes/no personality questions also lose discriminatory power because models generally refuse to take a position.

[Source](https://arxiv.org/pdf/2310.13798)
