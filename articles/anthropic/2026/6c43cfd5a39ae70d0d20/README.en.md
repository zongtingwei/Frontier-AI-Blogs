# Detecting and Countering Misuse of AI: September 2026

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/58534b62c55845941f009435a209d468b3cbebf0391059556986811939323505.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-09-10

An Anthropic Threat Intelligence report covering malicious uses of Claude identified and disrupted from December 2025 to August 2026, spanning seven areas: cyber operations, influence operations, surveillance, scams and fraud, conventional weapons, biological misuse, and illegal distillation. Cyber cases include the suspected Russian-linked GTG-20006 automating evasion-capable malware, a ShinyHunters-linked credential-harvesting and extortion operation that exported over 2,100 Azure AD tokens within roughly 34 hours of a supply-chain breach, and the China (Changsha)-based GTG-10007 running an autonomous vulnerability-discovery pipeline that surfaced over ten suspected zero-day findings in a month. Influence operations cover nine cases across Russia, Iran, Turkey, the Gulf, Bangladesh, Kenya and the UAE with mostly limited real reach (Breakout Scale mostly 2–4), surveillance involves commercial spyware vendors and Iran- and China-linked actors profiling, recruiting, and monitoring for stability control, weapons covers six cases including live-fire guided rocket tests, drone swarms, and electronic warfare software, biology gives five dual-use research cases highlighting the classifier dilemma of serving legitimate research while blocking misuse, and distillation alleges Chinese labs including Alibaba, Moonshot AI, DeepSeek, Zhipu, Xiaomi, SenseTime, and MiniMax extracted Claude chain-of-thought at scale via proxy networks and fraudulent accounts, with Alibaba activity showing over 151 million interactions observed May–July 2026. All involved accounts were banned, protections improved, and intelligence shared with industry and authorities.

## Practical use

Provides security researchers, AI developers, and policymakers with concrete TTPs across seven categories of AI misuse, threat actor indicators (IPs, domains, Telegram IDs), and technical details of distillation attacks, usable to improve platform detection rules, enterprise credential protection (especially AI API key management), and cross-industry threat intelligence sharing.

## Evidence and limitations

Findings rest solely on Anthropic's own platform visibility; real-world impact after activity left its platform relied on open-source verification and was often unconfirmed, and most influence operations had low actual reach. Some attributions are only low-to-medium confidence (e.g., GTG-14010's contractor status), biology cases do not name institutions or individuals, Anthropic itself notes its models' actual uplift in those cases was limited, weapons cases were mostly at development stage with no evidence of deployed usable weapons, and distillation scale is Anthropic's unilateral observation count, unverified by the named labs.

[Source](https://assets.claude.com/3e20b22f7b265665c2acf86ed3738f6c8ef83337.pdf)
