# Ollive AI keeps agents in check with the Decisions API and Codex

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

Ollive AI converts contract terms and regulatory requirements into conversational rules, and checks AI agent conversations item by item via the Decisions API—for example, verifying whether a healthcare support agent validates a caller's identity before reading out a member ID. When a violation is found, developers can inspect the issue in Codex (such as a privacy leak on the fourth turn of a conversation), add an identity-verification fix, and send three simulated calls to Ollive to verify the fix before deployment. In one pilot, rules Ollive built from a customer's internal evaluations matched results 8% more accurately than the customer's own evaluations, and flagged potential regulatory violations for investigation.

## Practical use

Shows a concrete automated workflow for industry-specific agent compliance review: turning requirements into decidable questions, passing rules and conversations together in a single request, and testing fixes with simulated calls—useful for designing similar agent behavior audit systems.

## Evidence and limitations

The data comes from Ollive AI and OpenAI customer stories and official reports, including the founder's own claim of the 8% accuracy comparison and usage impressions; it covers only a healthcare demo scenario and one customer pilot, with no independent third-party verification.

[Source](https://openai.com/business/customer-stories/ollive-ai-decisions-api)
