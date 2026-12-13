# Yes, Claude can do Nine Loops

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-25

Physics blogger Matt von Hippel had challenged AI to solve a frontier scattering-amplitudes problem—computing the N=4 super Yang-Mills amplitude to nine loops—using only academically realistic computing resources. Anthropic physicists Liam Fitzpatrick and Siddharth Mishra-Sharma used Claude Science (Fable 5.1) with the simple instruction "keep working on this until I tell you to stop" to complete the six-particle nine-loop planar N=4 SYM amplitude in one run; the bootstrap computation cost about $100 (equivalent to 96 CPU cores running for a week), with total cost of roughly $1,000–2,000, and Claude derived the result via both bootstrap and form-factor routes. Lance Dixon at SLAC independently verified the result, and afterward Song He's group at the Chinese Academy of Sciences also completed most of the nine-loop results with GPT-6 assistance.

## Practical use

It demonstrates that Claude Science can reliably execute fragile, long-chain physics computations unsupervised with only a simple prompt, suggesting bottlenecks experts consider infeasible may just reflect insufficient computing resources and software engineering practice; it also provides concrete case data and costs for gauging AI's current level in theoretical physics.

## Evidence and limitations

The result was verified by Lance Dixon, but the work concerns a toy-model theory, not real-world amplitudes; the authors note Claude used known, human-developed methods rather than new physics ideas, so no inference can be drawn about AI generating new physical principles. The blog was commissioned and paid for by Anthropic, and Dixon received Claude usage credits; month references in the text (e.g., GPT-6, Fable 5.1) reflect the original article's timing.

[Source](https://www.anthropic.com/research/yes-claude-can-do-nine-loops)
