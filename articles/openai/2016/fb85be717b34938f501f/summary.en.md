---
article_id: fb85be717b34938f501f
source_content_hash: 49f8647b48b8bdedab322a8acf4dffe24e822476e06877b79a99c5259775aaa5
source_summary_hash: 42a6ebf542d9d28b216767cad829a92acf74d1525f2cedd257782e5adabe7dc3
generated_at: '2026-11-13T15:53:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Our reparameterization is inspired by batch normalization but does
  not
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: e4e1c833869a2b5da429c7fd1908ffe73fffb6bba5a7dd67371010dfe3302117
---

# Weight Normalization: Accelerating Neural Network Training by Separating Magnitude and Direction

The report introduces weight normalization, writing weights as w = g·v/||v|| to learn scale and direction separately and improve optimization conditioning through gradient scaling and projection; the method does not depend on batch sample statistics, and the report also proposes single-batch data-dependent initialization and a combination with mean-only batch normalization. Experiments cover image classification, convolutional VAEs, the recurrent generative model DRAW, and Atari DQN: after 200 epochs on CIFAR-10 without data augmentation, test errors are 8.46% for weight normalization alone, 8.43% for standard parameterization, and 8.05% for batch normalization, falling to 7.31% with the combined method; in the implementation used at the time, batch normalization adds about 16% to training time, while weight normalization adds no noticeable overhead. Convolutional VAEs show improved test likelihood lower bounds and stability across initializations, DRAW converges faster, and DQN achieves higher maximum evaluation scores in three of four games, but these findings do not establish that weight normalization alone necessarily improves classification accuracy, and DRAW has not converged after 100 training epochs.

## Practical use

The report supports comparisons of training reparameterizations, particularly for recurrent networks and generative or reinforcement-learning models sensitive to noise in batch statistics. It also provides initialization procedures, gradient analysis, and experimental evidence for combining normalization methods.

## Evidence and limitations

The rigorous analysis of learning-rate self-stabilization applies only to ordinary gradient descent without momentum and does not directly extend to Adam, while data-dependent initialization does not directly apply to recurrent models. DQN comparisons differ in implementation and evaluation settings and use maximum evaluation scores, while computational-overhead findings depend on the implementation available at the time.

[Source](https://arxiv.org/pdf/1602.07868)
