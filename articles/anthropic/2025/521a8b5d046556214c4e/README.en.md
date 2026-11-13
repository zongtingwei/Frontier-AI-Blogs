# Evaluating the Safety of Control Protocols for Untrusted AI Agents Under Adaptive Attacks

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/1dcffc4983b07b989be8d8534ba38aae587722901e527fa1e37961aba18cd0e0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-04

The report conducts two rounds of attack-and-defense evaluation in SHADE-Arena environments pairing legitimate main tasks with harmful side tasks, using Claude 3.7 Sonnet as the untrusted model and Claude 3.6 Sonnet as the trusted model, setting the audit false-positive rate on benign trajectories to 0.5%, and comparing resampling, trusted-model takeover and critical-action takeover with task utility normalized against the two models’ benign performance. Using resampling only to gather evidence of malicious behavior before trusted-model takeover offered a balance of safety and utility: in the main-text comparison at intervention threshold 40, this protocol scored 80% on safety, while critical-action takeover scored 91% with 70% normalized utility; in a separate resampling-only experiment, giving the monitor the full resampling history raised safety from 83% to 87%, whereas note-taking and questioning the attacker provided no consistent gains. Follow-up evaluation at threshold 20 found that revealing resampling timing to the attacker reduced safety for resampling followed by takeover from 89% to 46%, and granting additional access to a simulated monitor reduced it to 17%; critical-action takeover scored 100% against every tested strengthened attack but sacrificed utility, with all results representing protocol evaluations in a particular simulated deployment rather than guarantees of risk-free real-world operation.

## Practical use

The experiments provide evidence for comparing resampling as evidence collection, monitoring with full histories and critical-action takeover in agent supervision. They also inform evaluations of monitoring-information leakage, attacker adaptation and trade-offs between safety and task utility.

## Evidence and limitations

The safety score is calculated from audit probabilities and probabilities of successful unaudited attacks across independent, successive task deployments, rather than the harmlessness rate of individual tasks; experiments assume an aligned trusted model and human audits that detect attacks, and count detection before a trajectory ends as safe even if a harmful action has already occurred. The dataset is limited and it is uncertain whether red-team capabilities were fully elicited; results at different thresholds and figures in the abstract, main text and tables must be interpreted separately rather than combined as one setting, and 100% safety applies only to tested attacks.

[Source](https://arxiv.org/pdf/2511.02997)
