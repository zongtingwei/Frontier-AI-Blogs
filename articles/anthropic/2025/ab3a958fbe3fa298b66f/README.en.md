# Mitigating the risk of prompt injections in browser use

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-24

The article explains how malicious instructions embedded in web pages, emails, and interfaces can hijack browser agents to perform unauthorized actions or leak information, and describes three defenses: reinforcement learning training, untrusted-content classifiers, and expert red-teaming. In Anthropic's internal adaptive Best-of-N attack evaluation, Opus 4.5 alone had an 8.0% attack success rate, dropping to 1.4% with improved defenses. These improvements supported the expanded Claude for Chrome rollout to Max users at the time, but the article explicitly notes prompt injection remains unsolved.

## Practical use

Helps browser agent developers understand the risks of combining untrusted content with action permissions, and offers a defense approach combining model training, runtime detection, and human red-teaming.

## Evidence and limitations

Attack success rates depend on internal attackers, test environments, and defense configurations, and do not represent a uniform risk level in real deployments. Low success rates can still cause substantial harm and do not guarantee immunity to unknown attacks.

[Source](https://www.anthropic.com/research/prompt-injection-defenses)
