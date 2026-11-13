# Anthropic Report: Red Teaming Language Models to Reduce Harms

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/5ba1b22a1d5040f946860c0ec42d9a6b476094a8a4443ce57b198c80b70d402b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-09-01

Anthropic’s 2022 study asked participants to elicit offensive or harmful outputs from models with 2.7B, 13B, and 52B parameters under different safety interventions, collecting about 40,000 attacks released in the hh-rlhf repository. Attacks were clustered into topics such as misinformation, violence, and discriminatory requests, with red-teamers rating misinformation attacks as more successful than digital-piracy attacks; comparisons of Plain LM, Prompted LM, rejection sampling, and RLHF found that the two techniques using red-team data produced fewer harmful outputs. Larger RLHF models became increasingly difficult to attack successfully, while other safety techniques showed little change with scale, and the report called for common red-teaming standards in a community lacking shared norms.

## Practical use

The report describes the design of red-teaming procedures in 2022, methods for categorizing attack topics, and comparative evidence on rejection sampling and RLHF for reducing harmful outputs. Its public dataset of about 40,000 attacks can be reused in safety evaluation research.

## Evidence and limitations

Results depend on Anthropic’s models, attacker population, and harm-scoring methods at the time, with attack success rated by the red-teamers themselves. The findings reflect the 2022 study and may not generalize to later models or other deployment settings.

[Source](https://assets.claude.com/82564d4ec2451b2eed2e0796b7c658fc989f0c1a.pdf)
