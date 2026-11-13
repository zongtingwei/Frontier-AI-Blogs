# Long context prompting for Claude 2.1

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-06

The article analyzes Claude 2.1's performance retrieving single-sentence information from 200K-token documents, suggesting some failures stem from the model's reluctance to answer based on an abruptly inserted sentence rather than failed retrieval. In official reproduction tests, prepending "Here is the most relevant sentence in the context:" raised the original score from 27% to 98%, showing that first directing the model to find relevant sentences changes behavior on such tasks.

## Practical use

A useful reference for debugging long-document QA: separately check information retrieval ability versus willingness to answer, and try prompting the model to extract evidence sentences before answering.

## Evidence and limitations

The improvement comes from a specific single-sentence retrieval benchmark and official reproduction, not a guarantee of 98% accuracy on all long-document tasks. The explanation that the model hesitates due to abrupt sentence insertion is the authors' inference, not an established mechanism.

[Source](https://claude.com/resources/articles/claude-2-1-prompting)
