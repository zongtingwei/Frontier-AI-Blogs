# Model Evaluation for Extreme Risks

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ecf79ca43258103066592940d96e4c050ec1c4c6e99fcf3c2ea524b21aff817f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-05-25

This May 2023 report by researchers from Google DeepMind, OpenAI, Anthropic, and other institutions proposes extending model evaluation to 'extreme risks'—risks involving tens of thousands of deaths, hundreds of billions of dollars in losses, or severe disruption to social and political order. It divides evaluations into two types: dangerous capability evaluations (covering nine categories including cyberattack, deception, persuasion and manipulation, weapons acquisition, long-horizon planning, AI development, situational awareness, and self-replication) and alignment evaluations of propensities to harmfully apply capabilities (e.g., pursuing long-term goals, power-seeking, resisting shutdown, colluding with other AIs). The report outlines a governance blueprint embedding evaluations in responsible training (scaling predictions from weaker models before training, periodic evaluations during training), responsible deployment (pre-deployment evaluation, gradually increased exposure, ongoing deployment reviews), transparency (incident reporting, sharing pre-deployment risk assessments, scientific reporting, educational demonstrations), and appropriate security (red-teaming, monitoring, containment, rapid response, system integrity), and lists limitations: evaluations cannot cover all risk pathways, capabilities may emerge or be hidden (capability overhang, deceptive alignment), the external audit ecosystem is immature, publishing evaluations and datasets may itself spread dangerous capabilities, and competitive pressure may lead to shallow safety improvements.

## Practical use

Useful for understanding classification frameworks and governance process design for frontier AI model risk evaluation: the Table 1 dangerous capability list serves as a reference for designing evaluations, the Section 3 four-stage training/deployment/transparency/security process can serve as an institutional policy template, and the Section 5 analysis of evaluation limitations (especially deceptive alignment and capability emergence) helps avoid over-trusting evaluation results. For policy researchers, the report provides concrete recommendation lists for developers and regulators.

## Evidence and limitations

The report is a conceptual framework and position paper with limited empirical cases cited (e.g., ARC Evals' self-replication evaluations of GPT-4 and Claude, OpenAI's cyber and chemistry tests, DeepMind's Make-me-say game); most content is normative recommendations rather than validated methods, and its quantitative risk descriptions and design standards (such as 'deception-resistant' evaluations) were largely unrealized at publication. It explicitly excludes structural risks and failures from low model capability.

[Source](https://arxiv.org/pdf/2305.15324)
