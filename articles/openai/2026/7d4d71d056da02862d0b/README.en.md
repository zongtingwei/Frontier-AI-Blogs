# Introducing ChatGPT Wallet

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

OpenAI introduced ChatGPT Wallet, a wallet that lets AI agents complete payments without access to users' actual card numbers. After adding a card once, users approve each purchase via Face ID or fingerprint, and the payment network then issues a token in place of the real card number. The product was built with American Express, Chase, Mastercard, and Visa, launched initially for US ChatGPT Pro subscribers aged 18+ via dots, and was released alongside a Commerce Partner Playbook guiding merchants on adapting to agent access and payments.

## Practical use

Explains the technical implementation of agentic payments (payment tokens, per-purchase approval, preserved card rewards and dispute protection) and gives concrete merchant-side guidance: claim business listings, configure CDN/firewalls to recognize Web Bot Auth signed requests, work with fraud-prevention providers to reduce false declines, and extend agent capabilities via plugins or WebMCP tools.

## Evidence and limitations

The post is an official announcement; at launch the product was limited to US ChatGPT Pro subscribers with eligible US-issued cards. The blog itself notes some sites may mistakenly block agent purchases and that agent commerce is still early; availability and features should be checked against official updates.

[Source](https://openai.com/index/introducing-chatgpt-wallet)
