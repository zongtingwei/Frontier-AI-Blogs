# Neural GPU: Model Extensions, Curriculum Learning, and Limits to Algorithmic Generalization

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/898b99d24b64306c51a934c596ff9a0188ce3c4b6470fef757355f79162d1fe7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2016-11-04

The report investigates whether Neural GPU can learn algorithms from arithmetic examples that generalize to longer inputs: the architecture repeatedly applies shared convolutions as input length increases, providing quadratic computation, and experiments run roughly 15 random seeds per configuration across 13 tasks, measuring generalization by the proportion of seeds exceeding 99% exact-output accuracy on longer test inputs. Larger models and designed curricula both improve results: a binary-to-base-4-to-decimal curriculum outperforms a transition through base 5 for decimal multiplication, offloading intermediate activations to the CPU and reducing batch size ease GPU memory constraints for larger models, and training on mixed arithmetic expressions of length 41 yields 30% exact-answer accuracy on binary expressions of length 201. High accuracy on random long inputs nevertheless masks structural failures involving long carry chains, symmetric numbers, and many leading zeros: among 1,121 decimal-addition training seeds, 94% of models cross a 50% error rate at carry lengths of 7–9 digits, adding difficult examples within the training length does not resolve longer carries, and input alignment helps addition but harms multiplication.

## Practical use

The report offers a reusable evaluation approach for algorithm learning that combines success rates across random seeds, exact-output accuracy, length extrapolation, and structured tests involving long carries and leading zeros. These checks help avoid concluding that a model has learned an algorithm solely from random tests.

## Evidence and limitations

Generalization to longer inputs is an empirical finding on finite tests, not proof of correctness for arbitrary lengths or inputs, and performance depends on model size, curriculum, and initialization. Results for complex binary expressions cannot be extrapolated to decimal expressions, and the report's estimates of training counts needed for extremely long carries are only rough extrapolations.

[Source](https://arxiv.org/pdf/1611.00736)
