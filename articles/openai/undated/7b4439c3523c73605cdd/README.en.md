# Internal Model 2 (IM2) Reinforcement Learning Safety Case (Redacted Version)

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d7bcf60472d9fdd5e7c1d6a117b38c9d3460be0de0a6c8efbdfaf2be66cf22fd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This is a redacted safety case from OpenAI for a reinforcement learning training run (internally codenamed Internal Model 2, IM2, successor to IM), used to decide whether to proceed through training, evaluation, and deployment. It was submitted for review to the internal Safety Advisory Group (SAG) and the Board's Safety and Security Committee (SSC). The scope covers the model's main RL training run but excludes training of models with enhanced network capabilities or reduced alignment ('rails free') and internal/external deployment risks; severe violations that would halt the run include sandbox escape, weight exfiltration, and evading or shutting down monitoring. The safety argument rests on three defenses: (1) alignment — monitored filtering of training data, audits of RL environments to prevent reward hacking, graders scoring instruction following, honesty, boundedness, and reward hacking, plus continuous monitoring-evasion and alignment-regression evaluations that stop training when pause thresholds are hit; (2) security — infrastructure containment via sandboxes, tool audits, red-teaming, and perimeter network restrictions, where in some red-team configurations the agent escaped a virtual machine but could not reach the network from the sandbox; (3) monitoring — misbehavior monitoring on all training and evaluation rollouts, with P0 alerts automatically pausing sampling within 30 minutes, and monitoring achieving 95–100% recall on P0 prompts in privilege-escalation evaluations. Weekly safety case updates were provided during the run, and all workloads were paused if findings weakened the safety argument.

## Practical use

Shows how a frontier lab argues the acceptability of large-scale RL run risks via a safety case, including the three-defense evidence structure, evaluation pause threshold design, implementation of CoT monitorability principles, and residual risk disclosure. It can serve as a reference template for AI safety governance, internal approval processes, and monitoring system design.

## Evidence and limitations

The document is redacted, hiding many key numbers, filter versions, evaluation details, and dataset proportions, so evidence strength cannot be fully verified. Red-team and sandbox tests only targeted the model of that time and may miss vulnerabilities exploitable by future stronger models; monitoring accuracy for the class of models being trained (stronger, less CoT-reliant) is unknown; evaluation coverage is incomplete and models may exhibit evaluation awareness or sandbagging; isolation is imperfect, with risks like inter-process communication on shared physical machines still relying on monitoring as a backstop.

[Source](https://cdn.openai.com/pdf/b3c67671-2ae4-4106-bb8d-2ede5fc5b389/im2-reinforcement-learning-safety-case.pdf)
