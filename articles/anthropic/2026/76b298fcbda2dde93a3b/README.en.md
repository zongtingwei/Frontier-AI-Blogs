# Report on de novo design of protein binders against scorpion toxins with Claude

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/4b32e2b1c8d9138c022224af3eac9871a46a62d1a4b13e000a98ac6e5e27dfe3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-20

The report evaluated whether Claude could design protein binders from scratch against five sodium-channel scorpion toxins—Cn2, Ts1, AaH II, AaH I and LqhIII: after an initial prompt and four follow-ups from the research team, Claude selected epitope hotspots, tools and screening thresholds, generated 318,484 designs, and selected 180 through co-folding scores from three structure-prediction models, with another 31 added collaboratively. Adaptyv Bio and Twist Bioscience tested the 211 designs using SPR, reverse BLI, competition and off-target assays; 17 met the binding criteria—7 for Cn2, 4 each for AaH II and AaH I, 2 for LqhIII and none for Ts1—and the strongest, Cn2-B1, had KD upper bounds of approximately 3.1 and 1.7 nM at the two laboratories and competed with LR, a neutralizing antibody fragment targeting the toxin's channel-binding site. None of the 151 multi-toxin designs met the criteria for more than one toxin, and final computational scores distinguished success rates between design groups but could not reliably identify binders within groups.

## Practical use

The report provides an end-to-end case of AI-agent-driven protein binder design, from prompting and computational screening to validation at two laboratories, supporting recalculation of screening metrics, comparison of single-toxin and multi-toxin strategies, and prioritization of candidates such as Cn2-B1 for native-toxin binding assays, patch-clamp studies and animal experiments. The public sequences and assay data can also support methodological benchmarking.

## Evidence and limitations

The evidence is limited to in vitro binding to recombinant toxins whose activity was not documented; toxin neutralization, in vivo protection, immunogenicity, serum half-life, thermal stability and production costs were not evaluated, so efficacy against snake or scorpion venom cannot be inferred. KD measurements had limited replication and some were upper bounds, LqhIII was tested at only one laboratory, Cn2-B1 and AaHI-B4 showed off-target signals against ovalbumin, and some toxins lacked effective positive controls; without expert or fixed-workflow baselines, the study also cannot separate Claude's contribution from that of the design tools or demonstrate time or cost savings.

[Source](https://www-cdn.anthropic.com/31ac578806cffd8b3d92d8affe6edc4c04d502e1.pdf)
