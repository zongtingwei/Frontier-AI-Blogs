# Introducing ChatGPT Wallet

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

OpenAI's official blog introduces ChatGPT Wallet: users add a card once, then review each purchase's items, total, and selected card and approve it via Face ID or fingerprint. After approval, the payment network supplies a token replacing the real card number, so merchants and the agent never see actual card details, while the card's rewards and eligible dispute protections are retained. The initial rollout, via dots with American Express, Chase, Mastercard, and Visa, targets US-based ChatGPT Pro subscribers aged 18 and older with eligible US-issued cards; the blog also publishes a Commerce Partner Playbook guiding businesses on claiming merchant listings, configuring CDN/firewalls to recognize agent requests via Web Bot Auth, working with payment and fraud providers to reduce false declines, and building plugins or WebMCP tools.

## Practical use

Explains the concrete agent-payment flow (card setup, per-purchase approval, tokenization) and current availability; businesses can use the Playbook's four areas to check their sites and payment/fraud systems so agent purchases aren't wrongly blocked or declined.

## Evidence and limitations

The wallet was at the time only available in the US to ChatGPT Pro subscribers in a small rollout, and the blog describes it as early stage, with some sites and risk systems still likely to block or falsely decline agent purchases. Parameterized authorization for fully delegating purchases (spending limits, categories, time windows) is official future planning, not yet implemented.

[Source](https://openai.com/index/introducing-chatgpt-wallet)
