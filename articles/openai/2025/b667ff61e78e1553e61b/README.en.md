# Deep Research System Card: Capabilities, Safety Evaluations, and Preparedness Risk Assessment

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/6662a84c7fdffc19ddecf969a7f00ba6216d7542b2dd9becd5354d6273da8f5a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-25

Deep Research is an agent capability powered by an early o3 version optimized for web browsing, using reinforcement learning on a research-focused browsing dataset to learn searching, clicking, scrolling, and interpreting web text, images, PDFs, and other files, alongside sandboxed Python analysis, to produce cited synthesis reports. Before release, OpenAI conducted external red-teaming, privacy and prohibited-content evaluations, and Preparedness assessments; mitigations reduced prompt-injection attack success to 0%–2.63%, prohibited-content and privacy performance was better than or close to o1's, and PersonQA accuracy and hallucination rates were 0.86 and 0.13. The model received Medium ratings in all four Preparedness categories—cybersecurity, CBRN, persuasion, and model autonomy—and was the first model rated Medium for cybersecurity, completing 47% of professional-level CTF challenges without browsing, scoring 68% on SWE-bench Verified, and solving 53% of SWE-Lancer IC SWE tasks for $87,708 in benchmark earnings; the report warns that browsing can contaminate evaluations, notes that CTF success fell after contaminated trajectories were filtered, and treats results as capability lower bounds.

## Practical use

The card explains the training of OpenAI's first browsing-agent model, measured prompt-injection defenses, and the methods and boundaries of its four-category Preparedness assessment. It provides a reference for designing agent safety evaluations and studying benchmark contamination.

## Evidence and limitations

These are OpenAI's self-reported evaluations dated February 25, 2025, and public benchmarks such as CTF tasks are vulnerable to browsing contamination, with the company treating measured results as capability lower bounds. Biological, nuclear, and autonomy risk judgments depend on internally constructed questions and subjective expert assessments and cannot be equated with conclusions about real-world capabilities or safety.

[Source](https://cdn.openai.com/deep-research-system-card.pdf)
