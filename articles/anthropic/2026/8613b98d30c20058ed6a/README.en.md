# Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

Anthropic's threat intelligence report describes dismantling GTG-23003, a recruitment network run by Moscow-registered company Skala Technologies LLC that was detected using Claude in September 2026 to build a CRM, write scripts in three languages, develop a monitoring app called OneClickVisa, and plan transit routes through multiple countries to Russia. The operation lured economically struggling jobseekers from Zimbabwe, the DR Congo and elsewhere with non-combat roles such as drivers and plumbers, offering one-time bonuses of about $15,000; around 190 people entered the process in September 2026, and at least 15 were recorded as having arrived in Russia. Anthropic, OpenAI, and Meta each banned related accounts and shared intelligence.

## Practical use

Helps AI platforms, social media companies, payment providers, and security teams recognize cross-platform tactics and evasion strategies used in deceptive recruitment; included IoCs and YARA rules can detect OneClickVisa app files, and the case shows that individually benign-looking requests must be assessed at the overall level to uncover abuse.

## Evidence and limitations

Facts rest on Anthropic's internal records, static app analysis, and information provided by Meta; authenticity of some documents (such as an apparent military letter) could not be independently confirmed, and whether promised wages were actually paid is unverified. The report is a single company's investigative conclusion, and complete disruption of the network is not confirmed.

[Source](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
