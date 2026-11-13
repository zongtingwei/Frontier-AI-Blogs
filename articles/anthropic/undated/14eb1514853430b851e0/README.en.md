# Sabotage Risk Report: Claude Opus 4.6

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/d5979442d3896ce3ee5a57bd71245bf71fec358045a152b9165ab6c98574d670.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report assesses autonomous sabotage risks from extensive organizational use of Claude Opus 4.6, considering whether coding access or influence over decisions could let the model tamper with systems or research findings and thereby increase the probability of future catastrophic outcomes; it builds on four claims: current training is unlikely to produce dangerous, coherent misaligned goals, alignment evaluations found no such goals, the model would struggle to conceal them during evaluations, and its opaque reasoning and long-horizon agency remain limited. Supporting evidence includes simulated scenarios, interpretability investigations, monitoring of internal and external pilot use, and external testing; SHADE-Arena covert side-task success was only 18% with monitored thinking and 16% without thinking, mathematics without chain of thought had a roughly 3.3-minute time horizon at 50% reliability, and a 427-fold kernel-optimization speedup showed capability overshoot. Mitigations include automated offline Claude Code monitoring covering at least 10% of code edits and commands for more than 90% of employees, with recall ranging from 91% to 100%, pull-request review, and model-weight safeguards such as outbound bandwidth limits and two-person access controls; the report examines eight risk pathways—sandbagging safety R&D, targeted sabotage, code backdoors, training-data poisoning, self-exfiltration, internal rogue deployment, sabotage of other AI developers' R&D, and sabotage of government decisions—and rates overall risk as very low but not negligible, with some content redacted and no automatic extension of the conclusion to future models.

## Practical use

The report illustrates sabotage-risk assessment under Anthropic's RSP AI R&D-4 standard, including its four central arguments, eight risk pathways, and quantitative monitoring and security measures. It can inform frontier-model risk reporting and alignment audit design.

## Evidence and limitations

This is a partially redacted, company-authored risk assessment based on indirect evidence from alignment evaluations, monitoring, and capability measurements; it acknowledges that behavioral backdoors caused by data poisoning, rare situational misalignment, and failures caused by future capability jumps cannot be fully ruled out. Evaluations such as SHADE-Arena and Subversion Strategy face limitations including insufficient elicitation or missing human baselines.

[Source](https://www-cdn.anthropic.com/f21d93f21602ead5cdbecb8c8e1c765759d9e232.pdf)
