# Introducing the Model Spec

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-08

On May 8, 2024, OpenAI released the first draft of the Model Spec, a document specifying how its models should behave in the OpenAI API and ChatGPT. It has three layers: objectives (helping developers and users, benefiting humanity, protecting OpenAI's reputation), rules (following the instruction chain, obeying laws, not providing harmful information, respecting creators' rights, protecting privacy, not generating NSFW content), and default behaviors (asking clarifying questions when needed, expressing uncertainty, not trying to change users' views). At the time, OpenAI planned to use it as guidance for researchers and AI trainers doing RLHF work and to explore whether models can learn directly from the document.

## Practical use

Useful for understanding OpenAI's official framework for behavioral trade-offs at the time, such as developer instructions taking precedence over user instructions and offering only information rather than regulated advice in sensitive domains, providing a reference for discussions of AI behavior-spec design.

## Evidence and limitations

This was the first draft from May 2024; OpenAI explicitly noted it was incomplete and would be adjusted over time, with an updated version released in February 2025. The examples in the document only illustrate the behavioral rules and do not constitute experimental validation of effectiveness or safety.

[Source](https://openai.com/index/introducing-the-model-spec)
