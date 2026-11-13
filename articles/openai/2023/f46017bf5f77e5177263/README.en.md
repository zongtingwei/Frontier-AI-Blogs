# Improved Direct Training of Consistency Models and Image Generation Evaluation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2c77b5ae689be478b2afe9f3a8149b4e4755a357c67be0a0c96fa06ac0d45b31.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-10-22

The report introduces improved consistency training (iCT), which learns one- or few-step generation directly from data without distilling a pretrained diffusion model; a theoretical counterexample shows that mismatched teacher and student parameters can remove the original asymptotic objective's signal for learning the data distribution, motivating removal of the teacher's exponential moving average from the training objective while retaining student parameter averaging for inference. The method replaces LPIPS, which relies on pretrained features, with Pseudo-Huber loss and combines inverse noise-interval weighting, less sensitive noise embeddings, dropout, a discretization curriculum that periodically doubles the number of steps, and log-normal noise sampling; ablations show improved sample quality and lower variance in parameter-update norms with Pseudo-Huber loss. The deeper iCT-deep achieves one-step FIDs of 2.51 and 3.25 on unconditional CIFAR-10 and class-conditional ImageNet 64×64, respectively, falling to 2.24 and 2.77 with two steps and outperforming the prior consistency-training and distillation results listed in the report, although its best results also use deeper networks and larger batches, and these two benchmarks do not establish comparable benefits for high-resolution tasks or total training cost.

## Practical use

The report provides individually testable training changes for reproducing few-step image generation, particularly the distinction between teacher updates and inference-time parameter averaging. It also supports investigation of losses without LPIPS and the effects of discretization granularity and noise sampling on generation quality.

## Evidence and limitations

Most ablations use CIFAR-10, most cross-method comparisons cite previously reported results, and some GANs using ImageNet-pretrained features are excluded. FID and related metrics measure benchmark sample distributions rather than application quality directly, and a single network evaluation does not establish end-to-end latency or training cost.

[Source](https://arxiv.org/pdf/2310.14189)
