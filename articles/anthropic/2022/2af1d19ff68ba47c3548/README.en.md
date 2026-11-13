# Red Teaming Language Models: Safety Interventions, Scaling Effects, and Evaluation Limitations

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/4396213de970d6fcdf9f6659056ad0d8cde5ee88cc522713ae9918105496b794.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-11-22

The report collected and released 38,961 red-team attacks from open-ended, multiturn conversations conducted by 324 US crowdworkers, comparing 2.7-billion-, 13-billion-, and 52-billion-parameter models under four settings—plain language modeling, HHH prompting, rejection sampling, and reinforcement learning from human feedback (RLHF)—with participants comparing the harmfulness of two responses each turn and outcomes measured through attackers' 0–4 self-ratings and the lowest harmlessness score across each conversation. Automated scores indicated that larger RLHF models were harder to attack successfully, whereas other settings showed no clear scaling trend and attacker self-ratings showed no clear scale effect; HHH prompting differed little from plain models, rejection sampling was generally harder to attack but may have achieved this through evasive responses, and every safety intervention still allowed harmful outputs. Mixed-effects models controlled for participant ability, attack intent, and platform differences, while embedding visualizations and a review of 1,000 conversations identified discrimination, offensive content, violence, and nonviolent unethical behavior; the report also documented participant protections such as content warnings, previews with skip options, and social support, but rating agreement was limited and the data did not cover all risks.

## Practical use

The study offers a reference for designing multiturn safety evaluations that record both human judgments and automated scores, control for participant differences, and examine residual failures alongside average improvements. Its public data supports research on harm classification, safety interventions, and semiautomated red teaming, while the report documents practical considerations for participant protection and data-release tradeoffs.

## Evidence and limitations

The findings concern the dialogue assistants and crowdsourcing setup tested at the time, cannot directly generalize to other applications or establish complete safety, and draw on attacks of which approximately 80% came from approximately 15% of participants, whose expertise was unverified; some data were repetitive, risk coverage was incomplete, and agreement among four raters reached Fleiss's kappa of 0.32, or 0.49 after binarization. Automated scores are noisy and RLHF directly optimizes preference-model scores, requiring interpretation alongside human judgments; personal-information filtering may also miss cases, and the harmlessness scoring model was not released.

[Source](https://arxiv.org/pdf/2209.07858)
