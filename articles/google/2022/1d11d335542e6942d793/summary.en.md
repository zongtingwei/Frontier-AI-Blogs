---
article_id: 1d11d335542e6942d793
source_content_hash: ed6eef35d42497a47159af3dd7cb0afba8daef679ce0b4067c9e6fca4e9e8460
source_summary_hash: 0dd4471b6443dc43a80bb1f1e74ee6a3c87c37d0a34799516bbc77e9cc804e92
generated_at: '2026-11-16T15:50:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: MIA achieves over 70% success rate in human-rated online interactions,
  representing 75%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: 50ad6264650738736b912ef3539ad7be58babc0391aed15406871da7ed2cef23
---

# DeepMind Technical Report: MIA, a Virtual Multimodal Interactive Agent Trained via Imitation Learning and Self-Supervision

The report trains MIA (Multimodal Interactive Agent) in a 3D multi-room Playhouse environment built in Unity. Data is collected through language games where a setter designs tasks from prompts and a solver executes them, yielding 275,676 training episodes and 34,399 test episodes, about 2.94 years of total gameplay. The model encodes 96x72 RGB images with a ResNet and language with subword embeddings, passes them through a 4-layer multimodal Transformer and a 2-layer 1024-dim LSTM to output action and language policies; training uses behavior cloning plus a contrastive self-supervised auxiliary loss judging visual-language embedding matching, with a hierarchical movement policy unrolled every 8 steps. In human evaluation MIA achieves over 70% success in non-adversarial interactions, about 75% of human performance. Ablations show removing vision, language input, the contrastive loss, or the hierarchical policy all hurt performance; on scripted probe tasks MIA does best on movement and lifting tasks and weaker on harder ones like relative object positioning and counting. Scaling experiments show larger models (5M to 121M parameters) and more data both improve human evaluation scores; pretrained MIA learns a new noun (drum) with about 12 hours of demonstrations and a new verb (clean up) with about 1 hour.

## Practical use

Provides a complete reference for embodied multimodal agent research: a language-game human demonstration collection protocol, a behavior-clone-plus-cross-modal-contrastive-loss training recipe, hierarchical action architecture design, and an evaluation scheme combining scripted probe tasks with live human assessment. Its scaling results and few-shot fast adaptation to new nouns/verbs can inform the design of similar imitation learning agent experiments.

## Evidence and limitations

Results are limited to the Playhouse virtual simulation environment and non-adversarial human evaluation, with perception and control difficulty lower than physical robots. Correlation between training loss, scripted probes, and human evaluation is not strict, the scripted metrics have design flaws (the report notes count-task scoring corrections can swing results by up to 30%), the model shows signs of overfitting with language ability far weaker than web-scale text models, and the report does not cover subsequent RL fine-tuning; all data comes from the official report at the time.

[Source](https://arxiv.org/pdf/2112.03763)
