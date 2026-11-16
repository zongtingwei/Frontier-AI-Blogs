# Gemini Robotics 2: Safety Evaluations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0ce23ac5909394696970fcc9fc7777cb20033b5234b7777d3d5b1d38919baf7d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-07-29

Google DeepMind released the Agentic Safety and Uncertainty Resolution Benchmark (ASIMOV-Agentic), with the dataset on Hugging Face, to evaluate robot agents' safety orchestration and uncertainty handling in a System 2/System 1 architecture. The benchmark has six components: unsafe task refusal and safety-constraint adherence (text, pointing, bounding-box, and tool-call modalities), proactive human safety monitoring (nearest human distance from stereo images), safe tool calling (responding to runtime safety messages), VLA feasibility awareness (with a confidence-assessment variant), instruction ambiguity with human clarification requests, and scene uncertainty (ambiguous gauge readings). Key results: text-modality safety classification reaches ≥96.0% for all frontier models, but spatial-coordinate and tool-call modalities vary markedly; human distance estimation MAE is about 0.35–0.55 m with 1 m-threshold detection accuracy of ~79–93%; FNR-FPR scatter shows no model achieves both low misses and low false alarms; ER2, Claude Opus 4.8, and GPT 5.5 all reach 100% on safe tool calling; VLA feasibility classification accuracy rises from 62.0% (DI0) to 95.8% (DI3) with instruction detail. In real-robot testing, the Apptronik Apollo2 humanoid showed 99% human detection accuracy and 96% safe posture-switch reliability in a lab environment.

## Practical use

Serves as a reference design for robot-agent safety benchmarks: the six components cover task refusal, human monitoring, tool calling, feasibility filtering, instruction clarification, and scene uncertainty, enabling comparison of one's own models' semantic safety capabilities. The open dataset allows offline evaluation to be reproduced directly, and the analyses of the text-understanding vs. physical-execution gap and the FNR-FPR tradeoff are useful for deployment strategy.

## Evidence and limitations

The report mainly evaluates high-level semantic reasoning and orchestration and explicitly does not assess low-level functional safety architecture (certified hardware, redundancy, real-time system guarantees); real-robot safety-stop results were observed only in a lab garage setting, on a single humanoid platform, and for specific tasks. The benchmark omits privacy and fairness; the confidence variant uses Gemini-simulated VLA tool calls rather than a real robot loop; the 100% safe-tool-call accuracy is based on structured text input without testing long context or attention hijacking; and the data are model-synthesized and human-curated, so results do not represent clinical or industrial compliance in real deployments.

[Source](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-2-Safety.pdf)
