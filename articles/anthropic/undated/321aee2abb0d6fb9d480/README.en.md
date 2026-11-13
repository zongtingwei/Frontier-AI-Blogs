# Toy Models of Superposition

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Using small ReLU networks trained on synthetic sparse data, the research shows models can represent more features than hidden dimensions via non-orthogonal directions, partially filtering interference nonlinearly—a phenomenon called superposition. Experiments and simplified theoretical analysis reveal that sparsity and feature importance drive phase transitions in representation strategies, producing varied geometric structures and monosemantic and polysemantic neurons. The authors also demonstrate absolute value computation in superposition and discuss implications for feature identification, adversarial robustness, and model safety analysis.

## Practical use

Provides reproducible experiments and an analytical framework for understanding that one neuron does not equal one concept, valuable for research on sparse representations, dictionary learning, and mechanistic interpretability.

## Evidence and limitations

Evidence comes mainly from small networks with artificially specified feature distributions; whether the geometric structures, training dynamics, and adversarial phenomena generalize to real large models remains uncertain, and the absolute value experiment does not prove arbitrary computation can be realized in superposition.

[Source](https://transformer-circuits.pub/2022/toy_model/index.html)
