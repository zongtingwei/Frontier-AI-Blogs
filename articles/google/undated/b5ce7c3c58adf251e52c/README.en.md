# An Approach to Technical AGI Safety and Security

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/df07271eead6a248a9f591f6c3f2f0bd3bbb2cf5b19bc1f04463bada732be285.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Google DeepMind's technical report outlines its approach to severe AGI risks, dividing them into misuse, misalignment, mistakes, and structural risks, and focusing technical mitigation on the first two. For misuse, the strategy is preventing malicious actors from acquiring dangerous capabilities, using dangerous capability evaluations and threat modeling to set capability thresholds, then layering secure post-training, jailbreak resistance, capability suppression, monitoring, access restrictions, and model weight security (e.g., encrypted processing in hardware enclaves), backed by red-teaming and inability/control safety cases. For misalignment, it proposes two lines of defense: model-level work such as amplified oversight (e.g., AI debate), steering model behavior, and robust training to build aligned models, and system-level measures borrowed from computer security that treat models as untrusted insiders via monitoring, sandboxing, and least-privilege access control. It also discusses enablers like uncertainty estimation, interpretability, and safer design patterns, and grounds the approach in five core assumptions, including continuation of the current paradigm, no human capability ceiling, possible development before ~2030 of Exceptional AGI (Level 4) matching or exceeding the 99th-percentile skilled adult, and approximate continuity of capabilities.

## Practical use

Offers a frontier lab's technical mitigation roadmap for severe AGI risks, covering dangerous capability evaluations and threshold setting, defense-in-depth designs against misuse and misalignment, how to build safety cases (inability, control), and research priorities in interpretability and uncertainty estimation—useful as a reference framework for AI safety research, evaluation design, and governance discussions.

## Evidence and limitations

The report frames itself as a research agenda, not a solution; many techniques are immature (interpretability is early-stage, and capability suppression/unlearning effects are contested). It covers only risks within foreseeable capability ranges, explicitly excluding structural risks, mistakes, governance, and superintelligence; it depends on assumptions like paradigm continuation and approximate capability continuity, and its AI timeline and acceleration-growth discussion is predictive analysis, not empirical findings.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf)
