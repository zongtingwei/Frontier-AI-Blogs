# PaLM-SayCan: Combining Language Understanding and Robot Skills for Task Planning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-08-16

The blog describes how PaLM-SayCan combined PaLM’s language understanding with executable robot skills, cross-checking candidate actions to break open-ended instructions into achievable steps. Google reported that integrating PaLM, compared with a less capable baseline model, improved planning success by 14%, execution success by 13%, and planning for long-horizon tasks involving at least eight steps by 26%. The system also used chain-of-thought prompting to interpret instructions, while experiments incorporated safe-command constraints, force limits, algorithmic protections, and emergency stops.

## Practical use

Offers a methodological reference for robot task planning: jointly evaluate actions proposed by a language model and the feasibility of actual skills, while measuring planning and execution separately.

## Evidence and limitations

The results come from an official research report, and the article gives neither sample sizes nor clarification on whether improvements are relative percentages or percentage points. Demonstrations primarily involved office micro-kitchen tasks at the time, with mechanical and intelligence challenges remaining; the results do not establish performance in general environments or guarantee safety.

[Source](https://blog.google/innovation-and-ai/products/making-robots-more-helpful-with-language)
