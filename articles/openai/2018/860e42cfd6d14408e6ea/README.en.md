# AI Safety via Debate: A Theoretical Framework and Preliminary MNIST Experiments

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/58b8999dda10e3c6bc3552287dd8d7b696a042b827765ceabf27f7cb5895da8f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-10-22

The report proposes supervising complex tasks through zero-sum debate: two agents state answers and alternate arguments, a human judge chooses the side providing more truthful and useful information, and proposed self-play training aims to make exposing errors more advantageous than maintaining lies; theoretically, agents with unlimited computation can address PSPACE problems under optimal play with a polynomial-time judge, but this does not establish practical model capabilities or reliable human oversight. Preliminary experiments use a fixed, pretrained sparse-image classifier as judge, let both debaters see the full MNIST image and alternately reveal nonzero pixels, and select actions with Monte Carlo tree search; with labels committed in advance, the honest side's mean win rates are 88.9% with 6 revealed pixels and 85.2% with 4, compared with judge classification accuracies of 59.4% and 48.2% on random-pixel inputs, and removing label commitment lowers win rates. The report discusses judge bias, comprehension limits, training instability, and safety vulnerabilities, proposing unvalidated directions such as rewarding justified uncertainty and improving judging mechanisms; natural-language debate remains a proposal, human cat-versus-dog image debates were only informal playtests, and the evidence does not establish that debate solves alignment.

## Practical use

The work offers an experimental framework for studying how weaker supervisors might assess stronger models through competing evidence. Its controls for label commitment, information visibility, and move order are useful references, alongside separate evaluation of judge correctness and debater persuasiveness.

## Evidence and limitations

The MNIST debaters have full access to the fixed judge through search on the test set, modeling an idealized setting without debater generalization error rather than demonstrating natural-language self-play training. Human value judgments, honesty at approximate equilibria, and training safety remain unvalidated, and the method does not independently solve distribution shift or adversarial robustness.

[Source](https://arxiv.org/pdf/1805.00899)
