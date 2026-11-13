# Understanding prompt injections: a frontier security challenge

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-11-07

The article explains prompt injection as third parties embedding malicious instructions in web pages, documents, or emails to steer AI away from user goals, with risk growing as agents access more sensitive data and run longer tasks. OpenAI describes layered defenses including instruction hierarchy training, automated monitoring, sandboxing, action confirmation, red teaming, and bug bounties, and recommends restricting data permissions, scoping tasks clearly, and reviewing critical operations. It stresses this remains an open research problem and these protections cannot guarantee attacks are fully blocked.

## Practical use

Useful as a security primer for agent users and product teams to identify untrusted-content risks and design least-privilege, explicit-authorization, and critical-action review processes.

## Evidence and limitations

The article is a conceptual and measures overview without defense success rates or systematic controlled testing. Descriptions of attack prevalence and specific product protections reflect observations at publication time and may not represent the current state.

[Source](https://openai.com/index/prompt-injections)
