# ELM: Language-Model-Driven Program Evolution and Conditional Design

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/16cbbfb8d37e593ce462b7083bff625c992072d98fb16d92965cfd55f8347f8b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-06-20

ELM uses a code language model as a mutation operator for genetic programming: a 300-million-parameter diff model edits Python programs, MAP-Elites retains diverse high-performing solutions by robot height, width, and mass, and accepted edits are used to fine-tune the mutation model, improving valid-edit rates, executable-program rates, and quality-diversity scores. In the two-dimensional Sodarace physics simulator, the study ran three independent searches for each of four human-written seed programs, evaluating 1.024 million candidates per run; after excluding results from the radial seed because of poor downstream adaptation, filtering at 50% or 80% of each niche's best performance produced datasets of 280,000 and 95,000 programs, and trained language models generated designs approaching the datasets' quality and diversity, with no clear sustained gains beyond 85 million parameters. Finally, discrete terrain codes or ResNet50 image encodings supplied conditional inputs, and PPO with a KL constraint trained models to generate terrain-specific robots that usually approached or exceeded the best of 1,024 candidates sampled from the dataset or pretrained model, although some training runs diverged and continuously varying tunnel heights still led to a fixed design, leaving robust environmental interpolation and sustained open-ended innovation unproven.

## Practical use

The study offers a research workflow for program-generation tasks with scarce domain examples: generate data through evolutionary search, learn from it with a language model, and apply conditional reinforcement learning. It also demonstrates separate evaluation of program validity, solution quality and diversity, and downstream environmental adaptation.

## Evidence and limitations

Evidence comes from simplified physics simulations and does not directly establish performance in physical robots; training and standard test sets came from the same search runs, the main out-of-distribution completion test covered only three programs and reported the best of 1,024 samples, and reinforcement-learning statistics excluded a small number of divergent runs. Seed choice affected downstream adaptation, high quality-diversity scores did not guarantee generalization, and the report did not achieve truly open-ended evolution.

[Source](https://arxiv.org/pdf/2206.08896)
