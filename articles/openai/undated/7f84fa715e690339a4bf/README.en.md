# First-Order Meta-Learning: Reptile's Method, Theory, and Few-Shot Evaluation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/cee317b913e935d1f7d3389d43446d59fb7b68f18386835032d4d5094ba5930a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report studies learning network initializations that adapt quickly to new tasks using only first-order derivatives and introduces Reptile, which repeatedly samples a task, performs multiple within-task SGD or Adam steps, and moves the initialization toward the resulting weights without FOMAML's explicit per-task training/test split; a single step is equivalent to joint training, whereas multiple steps produce different learning effects. Taylor expansions show that Reptile, FOMAML, and MAML updates contain terms that reduce average loss and align gradients across minibatches from the same task, with alignment explaining within-task generalization, although the approximation requires the product of step size and update count to be sufficiently small, and an alternative interpretation based on approaching each task's set of optimal solutions is only informal. Experiments cover sine-wave regression, Omniglot, and Mini-ImageNet, where Reptile achieved 49.97% one-shot and 65.99% five-shot accuracy in transductive five-way classification, versus 47.07% and 62.74% without transduction; sharing information through test-time batch normalization improved scores, overlap between FOMAML's final and preceding batches substantially hurt performance, and reinforcement learning attempts had not produced positive results.

## Practical use

Reptile provides a simple first-order meta-learning baseline and uses gradient alignment to explain the role of multiple within-task training steps. The findings guide checks of inner-loop batch splits, update counts, and test-time batch normalization to avoid mistaking evaluation-protocol differences for algorithmic advantages.

## Evidence and limitations

The main evidence comes from two few-shot image-classification benchmarks and a toy regression task, so it does not establish broad superiority; some MAML results are drawn from prior work, and Reptile experiments use three random seeds. The theoretical expansion requires small step sizes, the optimal-solution-set interpretation is not a rigorous convergence proof, and substantial gaps remain between training and test errors.

[Source](https://arxiv.org/pdf/1803.02999)
