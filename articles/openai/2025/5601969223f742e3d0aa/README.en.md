# OpenAI's February 2025 Report on Disrupting Malicious Model Use: Eight Threat Actor Cases

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c6c713850164b0479f7679ceb8ba605c0bf5c1fd38eec470a3217e1b5acfd923.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-01

This OpenAI threat intelligence update reviews a year of detecting, disrupting, and disclosing malicious model use, combining traditional investigations with its own AI tools and emphasizing intelligence sharing with upstream hosting providers and software developers, downstream social platforms, and open-source researchers. Its eight cases cover: “Peer Review,” suspected China-origin accounts that generated sales descriptions and debugged code for the “Qianyue Overseas Public Opinion AI Assistant” social media monitoring tool, whose code used Meta's llama3.1:8b and was not observed running on OpenAI models; “Sponsored Discontent,” a suspected China-origin operation generating English comments criticizing dissident Cai Xia and anti-US Spanish articles, marking the first observed successful placement in mainstream Latin American media and receiving a Breakout Scale rating of 4; a fraudulent employment scheme consistent with North Korean IT worker operations, using models for resumes, reference identities, interview answers, and coding after hiring; a Cambodia-origin “pig-butchering” translation scam primarily targeting men over 40 on platforms including LINE and Facebook; an Iranian influence operation in which one account generated content for both IUVM and STORM-2035, suggesting a previously unreported operator-level connection despite extremely low engagement; a suspected DPRK-linked cyber actor researching RDP brute-forcing and RAT tools, whose exposed staging URL was detected by multiple security vendors after intelligence sharing; “Empowering Ghana,” a covert influence operation targeting Ghana's presidential election, rated 2, with largely fabricated self-reported engagement and suspected inflated follower counts; and a Cambodia-origin Urdu–English “task” scam involving fraudulent reviews. Most accounts were banned, and findings were shared with peers including Meta and relevant authorities.

## Practical use

The report illustrates the distinctive visibility AI companies have into threats, the prompts and outputs used across influence operations, scams, cyber intrusions, and surveillance-tool development, and how sharing staging URLs and industry referrals can support detection and protection. Security teams, platforms, and policy researchers can use these examples to design detection points and cooperation mechanisms.

## Evidence and limitations

All findings depend on OpenAI's platform visibility; actor locations and nationalities are generally suspected or tentative, and the report repeatedly notes that it could not independently verify actual tool deployment, completed transactions, or audience reach. Breakout Scale impact ratings involve subjective judgments and require input from other stakeholders, while OpenAI lacks visibility into activity running on other providers' models.

[Source](https://cdn.openai.com/threat-intelligence-reports/disrupting-malicious-uses-of-our-models-february-2025-update.pdf)
