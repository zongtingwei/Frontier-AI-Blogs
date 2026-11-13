# n8n turns natural language into workflow automations with Claude

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

To solve the difficulty of generating complete workflow JSON in one shot, n8n switched to having Claude add, connect, and configure nodes one at a time via discrete function calls, embedding creation and debugging conversations inside the product. The team says the first version shipped in about two months; initial generation typically takes about three minutes versus 10–30 minutes of manual building, and the system completes roughly 80% of a target workflow's setup. The architecture later evolved into multi-agent, with code generation and finer-grained interaction under exploration.

## Practical use

Offers a design reference for structured object generation: break large complex outputs into controlled tool operations and give the model access to internal product state to support debugging.

## Evidence and limitations

The 80% figure refers to workflow build completion or effort, not success rate or reliability guarantees. Engineers still make final adjustments, model comparisons lack detailed evaluation data, and code generation and incremental interaction remain exploratory.

[Source](https://claude.com/customers/n8n)
