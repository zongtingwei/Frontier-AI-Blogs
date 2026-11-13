# GPT-1 Technical Report: Improving Language Understanding by Generative Pre-Training

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/eb81a65e0856bd38e855e1f1de6ee12e7c3eb92ae05c8270d345a475beb631d0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes a semi-supervised framework that first pretrains a 12-layer Transformer decoder with 768-dimensional states, 12 attention heads, and a BPE vocabulary built with 40,000 merges on BooksCorpus, comprising more than 7,000 unpublished books, using an unsupervised language-modeling objective, then performs discriminative fine-tuning on labeled data; fine-tuning adds only a linear output layer after the final Transformer activations, uses traversal-style input transformations for structures such as sentence pairs and document–question–answer concatenations, and adds an auxiliary language-modeling objective with λ=0.5 to improve generalization and convergence. The general-purpose model set then-state-of-the-art results on 9 of 12 studied tasks, with absolute improvements of 8.9 percentage points on Story Cloze, 5.7 on RACE, and 1.5 on MultiNLI, a GLUE score of 72.8 versus the previous best of 68.9, and a CoLA score of 45.4 versus 35.0, but achieved only 56% on the small RTE dataset versus 61.7% for a multitask biLSTM. Ablations found an average drop of 14.8% without pretraining and 5.6 points when replacing the Transformer with a single-layer, 2,048-unit LSTM, while zero-shot analyses suggested that generative pretraining steadily acquired multiple task-relevant capabilities during training.

## Practical use

The report explains the GPT series’ original two-stage training approach, its model specifications and hyperparameters—including Adam, a 2.5e-4 learning rate, 100 epochs, and 512-token sequences—and concrete methods for representing structured inputs during fine-tuning. Its ablations and layer-by-layer transfer analyses offer practical reference points for designing pretraining and fine-tuning pipelines.

## Evidence and limitations

The results reflect BooksCorpus pretraining and benchmarks from around 2018, rather than current performance leaders, and the model underperformed multitask baselines on small datasets such as RTE. The report is a preprint marked as work in progress, and its zero-shot analyses use specific heuristics rather than rigorous tests of instruction-following ability.

[Source](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
