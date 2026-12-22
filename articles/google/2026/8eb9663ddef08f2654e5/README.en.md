# Gemini Helium Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d496a685081901ae3eca40e5fef0ca92e78dcebd86e684b77e4d52eeaaf9b276.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-12-18

This is the official model card for Gemini Helium, published in December 2026. Helium is adapted from Gemini 4 Hydrogen and positioned as balancing intelligence, speed, and efficiency for high-throughput low-latency workloads, parallel subagents, multi-step agentic coding, knowledge work, and everyday assistance. It accepts text, image, audio, and video input with a unified context window up to 1M tokens (128K default synchronous output, extendable to 1M via background long decoding), and is distributed through the Gemini app, Gemini API, Google AI Studio, Google Antigravity, Search AI Mode, and select Workspace features. Benchmarks cover general capabilities, agentic coding, knowledge work, multimodal understanding, long context, and science and reasoning, with results as a December 2026 snapshot. In training and development safety evaluations, image-text safety improved 3.50pp over Hydrogen, text safety was flat, multilingual safety dropped 0.40pp, excessive refusals decreased 6.00pp, and tone scores fell 2.00pp. On frontier safety, comparative MCC evaluations against Gemini Argon showed general capability gains but below the MCC threshold, so full critical capability evaluations were not triggered; however, since it could not be ruled out that Argon reached the biological and cybersecurity CCLs, targeted evaluations were run for Helium, concluding that its Biological and Cybersecurity CCLs could not be ruled out, while the CBRN chemical/radiological/nuclear TCL, harmful manipulation CCL, and ML R&D-related CCLs were not reached, and no determination was made on the scheming and situational awareness TCLs in the loss-of-control domain. Mitigations include pretraining data filtering, supervised fine-tuning and RL alignment, product- and system-level safety filtering, usage monitoring, and hardened protections against CBRN and cybersecurity misuse.

## Practical use

Helps developers and enterprises understand Helium's input/output specs, suitable use cases, distribution channels, and the vendor's self-reported safety evaluation gaps before selection and deployment. The frontier safety section serves as a concrete reference for understanding capability-threshold evaluation processes (MCC, CCL/TCL).

## Evidence and limitations

The report is a Google DeepMind self-description; architecture, training data, and hardware details defer to the Gemini Hydrogen model card, so this card provides no independent information. Benchmark tables lack concrete values in the text, vendor-reported evaluations are not third-party verified, and CCL/TCL conclusions are mostly 'could not rule out' rather than negative determinations. Knowledge cutoff is March 2026 (some domains possibly older), the model can hallucinate and occasionally time out, and higher thinking levels consume more tokens.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf)
