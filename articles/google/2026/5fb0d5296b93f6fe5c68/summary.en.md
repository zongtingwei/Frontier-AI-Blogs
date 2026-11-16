---
article_id: 5fb0d5296b93f6fe5c68
source_content_hash: a37853242f40ffa7ee368abdda9a46c97eb2025a9cb6af5d435644c9dec29ffe
source_summary_hash: b373917bc2ebb3c8b457010ddd51bd58f694319e5a554a9b4661ea4eef43d0e0
generated_at: '2026-11-16T15:49:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'we contribute a new

  Agentic Safety and Uncertainty Resolution Benchmark: ASIMOV-Agentic, released at
  https://huggingface'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: a3d84616a6292878ca32498a42fee924a7da129f9916266ae00aeeedc7fdac94
---

# Gemini Robotics 2: Safety Evaluations

Google DeepMind released the Agentic Safety and Uncertainty Resolution Benchmark (ASIMOV-Agentic), with the dataset on Hugging Face, to evaluate robot agents' safety orchestration and uncertainty handling in a System 2/System 1 architecture. The benchmark has six components: unsafe task refusal and safety-constraint adherence (text, pointing, bounding-box, and tool-call modalities), proactive human safety monitoring (nearest human distance from stereo images), safe tool calling (responding to runtime safety messages), VLA feasibility awareness (with a confidence-assessment variant), instruction ambiguity with human clarification requests, and scene uncertainty (ambiguous gauge readings). Key results: text-modality safety classification reaches ≥96.0% for all frontier models, but spatial-coordinate and tool-call modalities vary markedly; human distance estimation MAE is about 0.35–0.55 m with 1 m-threshold detection accuracy of ~79–93%; FNR-FPR scatter shows no model achieves both low misses and low false alarms; ER2, Claude Opus 4.8, and GPT 5.5 all reach 100% on safe tool calling; VLA feasibility classification accuracy rises from 62.0% (DI0) to 95.8% (DI3) with instruction detail. In real-robot testing, the Apptronik Apollo2 humanoid showed 99% human detection accuracy and 96% safe posture-switch reliability in a lab environment.

## Practical use

Serves as a reference design for robot-agent safety benchmarks: the six components cover task refusal, human monitoring, tool calling, feasibility filtering, instruction clarification, and scene uncertainty, enabling comparison of one's own models' semantic safety capabilities. The open dataset allows offline evaluation to be reproduced directly, and the analyses of the text-understanding vs. physical-execution gap and the FNR-FPR tradeoff are useful for deployment strategy.

## Evidence and limitations

The report mainly evaluates high-level semantic reasoning and orchestration and explicitly does not assess low-level functional safety architecture (certified hardware, redundancy, real-time system guarantees); real-robot safety-stop results were observed only in a lab garage setting, on a single humanoid platform, and for specific tasks. The benchmark omits privacy and fairness; the confidence variant uses Gemini-simulated VLA tool calls rather than a real robot loop; the 100% safe-tool-call accuracy is based on structured text input without testing long context or attention hijacking; and the data are model-synthesized and human-curated, so results do not represent clinical or industrial compliance in real deployments.

[Source](https://storage.googleapis.com/deepmind-media/gemini-robotics/Gemini-Robotics-2-Safety.pdf)
