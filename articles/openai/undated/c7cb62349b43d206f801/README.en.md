# AI Coding Agents in Scientific Research: An Exploratory Report on Eight Scientific Computing Cases

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/195870578f3cdc21128252d2ab0dcdafeb70f6783c086e8c96f24d035adee127.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report presents exploratory cases from eight independent teams applying LLM coding agents to scientific computing, mainly in the life sciences, spanning lightweight maintenance, targeted optimization, framework migration, language rewrites, hardware-specific redesign, and extensions to statistical analysis tools. Contributor-reported case results include a PyTorch migration released as MHCflurry 2.2.0 with predictions matching within tolerance; rustar-aligner's rewrite of STAR achieving 99.815% single-end and 99.883% paired-end alignment agreement; RustQC reducing sequential QC runtime on 186 million reads from 15 hours 34 minutes to 14 minutes 54 seconds and disk I/O from 2.5 TB to 0.1 TB; HelixForge running approximately 59.6 times faster end to end than BamSurgeon on matched benchmarks; hifiasm runtime reductions of 25.1% on synthetic benchmarks and 14.7% on real human data; bayesm-rs meeting predefined posterior-agreement criteria with 2–20-fold speedups; and zero-shot HI.SIM optimization cutting runtime by 30.97% while preserving byte-identical output. Except for HI.SIM, human effort largely shifted toward task definition, validation framework design, and result interpretation; the report emphasizes unreliable agent self-evaluation and bottlenecks in validation and collaboration with maintainers, or stewardship, and offers economic savings scenarios based on explicit assumptions.

## Practical use

Teams planning to maintain, optimize, or rewrite scientific software with coding agents can use its project taxonomy, validation strategies—including byte-level equivalence, numerical tolerances, posterior agreement, and simulation-based calibration (SBC)—and experience evaluating real data. It also informs decisions about communication with upstream maintainers, attribution, and long-term maintenance arrangements.

## Evidence and limitations

The eight cases were retrospective, nonrandomly selected, and conducted without a common protocol; the report explicitly states that it did not independently reproduce benchmarks or validate results, so these contributor-reported figures cannot support comparisons between models or agent systems. Economic savings are rough scenarios based on public parameters and assumptions, and projects were largely led by interested parties, creating selection bias.

[Source](https://cdn.openai.com/pdf/scientific-computing-in-the-age-of-agentic-ai-an-exploratory-field-report.pdf)
