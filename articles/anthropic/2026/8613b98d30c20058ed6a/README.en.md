# Disrupting the use of Claude in a deceptive recruitment operation for Russia's war in Ukraine

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

Anthropic's threat intelligence team reports that in September 2026 it discovered and banned at least 12 accounts operated by Moscow-registered company Skala Technologies LLC (operation GTG-23003). The operation lured economically struggling job seekers in Zimbabwe, the Democratic Republic of Congo, Ecuador and other countries into joining the Russian armed forces through fake job offers. The operators used Claude to build a CRM to track recruitment, draft scripts in English, French and Spanish, plan routes transiting multiple countries, and develop the OneClickVisa app that monitors location and call/SMS records; Claude refused requests to forge bank statements and replicate travel documents. In September 2026 about 190 people entered the recruitment pipeline, at least 61 obtained visas, at least 15 arrived in Russia, and one record shows enlistment. Meta partly explained that ads on its platform steered users toward channels like Telegram.

## Practical use

Helps security teams recognize AI-driven deceptive recruitment patterns; compromise indicators (IoCs) and YARA rules are provided to detect OneClickVisa app files. It also shows that platforms need to analyze seemingly normal activity holistically across accounts and tasks to uncover such networks.

## Evidence and limitations

Conclusions rest on internal records Anthropic reviewed, static analysis of the app, and separate reports from Meta and OpenAI; the authenticity of some letters could not be independently verified. It is unknown whether recruiters actually received promised pay, no evidence was found that the FSB or military commissariats directly directed or funded the company, and there is no evidence that bribes were actually paid.

[Source](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
