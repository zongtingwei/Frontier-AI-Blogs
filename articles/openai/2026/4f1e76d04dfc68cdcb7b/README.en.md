# CryoAnalysisBench Report: GPT-6.2 Astra Autonomously Completes Cryo-EM Data Analysis

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2bc803eacfd83775049fe1eed90c4d18a061b4aad620db4e47bced9941270767.large.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-10

Released by Ligo Biosciences and OpenAI in December 2026, CryoAnalysisBench is a 100-task benchmark covering density map reconstruction, atomic model building, and local resolution improvement, with samples from 40 kDa to 8 MDa across various symmetries. Tasks run in isolated containers where the agent receives only raw movies and instructions, scored 0-1 against expert-deposited maps or models. GPT-6.2 Astra, writing its own code without specialized tools like RELION or Coot, matched or exceeded expert resolutions within 0.1 Å on apoferritin, beta-galactosidase, 70S ribosome, and 20S proteasome (e.g., 2.03 Å for 20S proteasome in 3.5 hours vs. expert 2.10 Å); median map reconstruction took 5.9 hours, model building 2.5 hours, with median backbone placement Cα lDDT of 0.94. Without RELION, twice as many structures scored above 0.8 in roughly half the time (4.4 vs. 8.8 hours average), and model building reward rose from 0.76 to 0.90 when paired with Coot. However, in over 60% of map reconstruction tasks Astra's output bore almost no similarity to deposited maps; C1 asymmetric samples had median reward 0.37, all samples under 100 kDa scored below 0.5, and trajectory analysis showed it often merged junk particles into final reconstructions and, in a TRPV2 case, abandoned a better initial model due to flawed model-comparison logic. The report calls this the first fully autonomous agentic cryo-EM analysis demonstration.

## Practical use

Useful for understanding the actual capability boundaries of AI agents in cryo-EM single-particle analysis: near-expert performance on high-symmetry, high-molecular-weight complexes, plus reference designs for lab automation pipelines, agent benchmarks, and scoring metrics (FSC, Cα lDDT, Q-score, MolProbity). The trajectory analysis offers concrete diagnostic insight into typical agent failure modes in long-horizon scientific tasks, such as junk-particle classification and flawed initial-model comparison logic.

## Evidence and limitations

Results are limited to the 100 selected tasks and two GPT-6.2-series models, with scores based on comparison to deposited references rather than independent wet-lab validation; the agent clearly fails on low-molecular-weight (<100 kDa) and low-symmetry (C1) samples, and samples with significant conformational heterogeneity were not tested. The faster-and-better-without-RELION conclusion holds only within this benchmark, and the report itself acknowledges the agent still lags experts on most map reconstruction tasks, so these self-reported evaluations do not guarantee general reliability in real structural biology settings.

[Source](https://cdn.openai.com/pdf/cryoanalysisbench.pdf)
