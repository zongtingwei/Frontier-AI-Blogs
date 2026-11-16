# Frontier Safety Framework, Version 1.0

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/3c073cd5c7a0dd03a07d0cc826fd9d5c76801f57441ac37ef6b2163e9261543d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google DeepMind's first Frontier Safety Framework technical report addresses severe risks from future highly capable foundation models. Its core concept is Critical Capability Levels (CCLs) — capability thresholds above which a model could pose elevated risk absent mitigations — initially covering autonomy, biosecurity, cybersecurity, and ML R&D. The framework has three components: defining CCLs, running regular early-warning evaluations (triggered every 6x effective compute or every 3 months of fine-tuning progress, with sufficient safety margin before CCLs are crossed), and applying mitigations when thresholds are met; security mitigations (preventing weight exfiltration) span levels 0–4 and deployment mitigations (managing access to critical capabilities) span 0–3, with the top level, fully preventing access, remaining an open research problem. The report plans implementation by early 2025 and reserves options to pause deployment or development if thresholds are crossed.

## Practical use

Shows how a frontier AI lab translates responsible capability scaling principles into operational procedures, including CCL threshold definitions, evaluation trigger frequency design, tiered security and deployment mitigation tables, and deployment gates requiring safety cases and red-team verification — a useful reference for organizations designing similar capability evaluation and risk management protocols.

## Evidence and limitations

The report states the framework is exploratory and based on preliminary research, with CCLs and analyses expected to change substantially; CCLs rest on anticipatory analysis rather than empirical evidence of realized harms, and the highest deployment mitigation tier is not yet technically realized. It describes protocols as planned at the time, so actual execution and later revisions are not reflected in this version.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/introducing-the-frontier-safety-framework/fsf-technical-report.pdf)
