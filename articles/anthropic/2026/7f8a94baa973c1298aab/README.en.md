# How Deterministic Viral Data Access Improves Scientific Agent Retrieval Reliability

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/8086fbb3b8f36ff7f291ba6ce6d1945309851dfc615e2bfaa59fde4b308d11c0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-04

The report evaluates the accuracy and reproducibility of scientific agents retrieving public viral sequence data using the manually verified VirBench benchmark: 120 queries covering 40 pathogens, each combining 1–9 filters, with counts from the NCBI Virus web interface as references and six agents each evaluated three times. The authors introduce gget virus, a deterministic retrieval tool that standardizes query semantics, processes metadata and sequences in stages, and supports failure recovery; average agent accuracy ranged from 16.9% to 91.3% without an explicit requirement to use it and rose to 90.0%–99.7% when its use was required, with repeat-run stability of 0.92–1.00 and generally lower runtimes and tool-call counts. In a repeated 24-hour stress test, median storage per query was 0.4 MB versus 2.2 and 2.6 MB for two baselines, while providing more metadata fields; these results measure retrieval-count agreement and resource use, with some failed or unparseable agent runs retried or excluded, and do not demonstrate downstream biological discoveries or clinical benefits.

## Practical use

The study offers a reference for evaluating scientific agents' data access by separately checking retrieval accuracy, repeat-run stability, resource use, and erroneous reprocessing of tool outputs. It can inform traceable dataset construction and retrieval-quality audits.

## Evidence and limitations

Determinism assumes a fixed database state, while the tool still depends on remote services, network access, and upstream annotation quality; matching counts alone cannot establish that every returned record is correct, and the unreleased full VirBench limits independent verification. Model results are snapshots of the versions and evaluation settings used, the handling of failed runs affects interpretation, and residual parameter errors and unnecessary postprocessing prevent conclusions that agents can reliably complete entire research workflows.

[Source](https://arxiv.org/pdf/2606.06749)
