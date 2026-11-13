# JetBrains builds developer tools with Claude in Amazon Bedrock

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

JetBrains integrates Claude via Amazon Bedrock into IDE features and its multi-model coding agent Junie, used for documentation generation, refactoring, and complex development tasks. Internal benchmarks report a 19% improvement in documentation generation metrics and a 59% improvement in refactoring success (measured by syntactic correctness) versus an unnamed model. Junie's workflow accepts tasks, explores the project, submits a plan for developer review, then implements and tests code, balancing autonomy with developer control.

## Practical use

Useful for seeing how to embed model capabilities in an IDE, select models via task benchmarks, and design a coding agent with plan review before changes.

## Evidence and limitations

The comparison model, datasets, and full evaluation methodology are not disclosed. chrF text similarity and syntactic correctness do not directly indicate factual accuracy of documentation or functional correctness of code, and task completion rates apply only to their benchmark scope.

[Source](https://claude.com/customers/jetbrains)
