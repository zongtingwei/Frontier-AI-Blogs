---
article_id: 8bab9955d6f741026f73
source_content_hash: 23744acd3d6c41c0aec92d8718b45b06ebe9aed0f86d6f23ca46c45b3bda8083
source_summary_hash: cb2992db5c77cb5c09383003217127767ab373af622d74326f24c9a11f0a80d1
generated_at: '2026-11-19T05:33:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'AUTO RT: E MBODIED F OUNDATION M ODELS FOR'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:17+00:00'
  input_hash: 99d54c7dc7d561a2aca9b3296baec0189e2b6327cc1218ccd7fa154ee8ff6215
---

# AutoRT: Embodied Foundation Models for Large Scale Orchestration of Robotic Agents

A Google DeepMind technical report on AutoRT, a system that uses VLMs for scene understanding and LLMs to generate and filter task instructions, orchestrating a fleet of real-world mobile manipulator robots to autonomously collect data. The pipeline includes navigation exploration, VLM scene description, LLM task generation, affordance filtering via a 'robot constitution' (foundational, safety, embodiment, and optional guidance rules), and execution sampled among teleoperation, scripted grasp policies, and RT-2 based on human supervision bandwidth. Over 7 months, 53 robots were deployed across 4 office buildings (peak 20+ concurrent), collecting 77,000 real robot episodes with 6,650+ unique instructions, with one human supervising 3-5 robots. AutoRT-collected data showed higher language-embedding L2 distance and visual diversity than Language Table, BC-Z, and RT-1 baselines; LLM-generated tasks had ~1.5x the feasibility of template language (guided feasibility 58/75, relevance 46/75). Adversarial tests showed that when constitution prompts were used for both generation and filtering, 83% (25/30) of tasks were safe; unsafe generation with constitution filtering reached 87% (13/15) safe with 94% (34/36) rejection recall, while constitution generation plus constitution filtering had 67% (26/39) recall. Co-fine-tuning RT-1 with AutoRT data mixed 50-50 with original pretraining data improved highly generalized grasping from 0% to 12.5% and wiping from 10% to 30%.

## Practical use

Useful for understanding system design of foundation-model-orchestrated robot fleets for large-scale real-world data collection, including constitution-prompt safety filtering, quantitative diversity evaluation (language embedding distance and k-means visual clustering scores), and trade-offs in human supervision ratios and collection policy sampling. The appendix's full prompts, scripted grasp pseudocode, and adversarial experiment setups are directly reusable by robot data-collection system designers.

## Evidence and limitations

RT-2 achieved only 4.7% success during collection and scripted policies 21%, so automated policy quality was limited; constitution prompts cannot guarantee full LLM rule compliance and some unsafe tasks passed filtering, so human oversight remains necessary. Collected data is sparse and diverse with few samples per task, making training difficult; RT-1 co-fine-tuning gains were modest and the report itself calls them preliminary; there is an information bottleneck between scene descriptions and LLMs that propagates perception hallucinations. All results are company-reported from Google office deployments at the time.

[Source](https://auto-rt.github.io/static/pdf/AutoRT.pdf)
