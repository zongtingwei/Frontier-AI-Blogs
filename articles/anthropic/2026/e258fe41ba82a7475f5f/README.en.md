# Strengthening our defenses against distillation attacks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-12

The article describes three categories of measures Anthropic uses against distillation activity that unauthorized parties use to extract Claude's capabilities: restricting the flow of reasoning content, using a two-stage classifier to block extraction, and raising the cost of repeated attempts through rate limits, bans, and charges. Anthropic estimates that after the new defenses, the number of reasoning tokens extracted from its own platform dropped roughly 90–99%. The article also reports reasoning summaries weaken distillation training effectiveness, and acknowledges the defenses required some legitimate integrations to change and still misblock some requests.

## Practical use

Gives model providers a defense reference spanning inference-content access control, behavioral detection, and account governance, plus an approach to measuring impact via extraction volume and downstream training effectiveness.

## Evidence and limitations

The effectiveness figures are vendor estimates for its own platform; durability is unknown and the defenses have not yet faced highly sophisticated, sustained bypass attempts. Allegations against other companies are Anthropic's claims and are not independently verified in the article.

[Source](https://www.anthropic.com/news/distillation-defenses)
