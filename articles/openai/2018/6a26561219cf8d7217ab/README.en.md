# GamePad: A learning environment for theorem proving

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-06-02

The article introduces GamePad, an environment for exploring machine learning methods within the Coq proof assistant, exploiting interactive proofs' step-by-step construction of machine-checkable proofs for research with human oversight. The authors use the system to synthesize proofs for a simple algebraic rewrite problem and train baseline models on the formalization of the Feit-Thompson theorem, studying a state-evaluation task predicting remaining proof steps and a policy-prediction task predicting the next proof step.

## Practical use

Provides a concrete example of turning theorem proving into trainable state-evaluation and step-prediction tasks, useful as an environment entry point for proof-assistant research.

## Evidence and limitations

The abstract gives no baseline accuracies, proof success rates, or training scale. Training models on the Feit-Thompson formalization does not mean the system independently completed a full proof of the theorem.

[Source](https://openai.com/index/gamepad)
