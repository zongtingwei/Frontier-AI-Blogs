# Introducing ChatGPT Wallet

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-13

The blog introduces ChatGPT Wallet, built with American Express, Mastercard, and Visa: users review each item, total, and card and pass a security check, after which the payment network issues a token so agents and merchants never handle real card details. At publication it had begun rolling out gradually via dots, initially limited to US users aged 18 or over holding eligible US-issued cards with a ChatGPT Pro subscription. An accompanying merchant guide covers product information, agent website access, and adapting payment fraud controls.

## Practical use

Merchants can use it to map agent-commerce integration requirements, including identifying signed requests via Web Bot Auth, checking CDN or firewall blocking, and working with payment and fraud-control providers on legitimately refused transactions.

## Evidence and limitations

It is an official product announcement with no independent security assessment or transaction success-rate data; the original text acknowledges that some websites and fraud systems may still block legitimate purchases. Pre-authorization by budget, category, or time window and fully delegated agent purchases remain future concepts, as the process still required per-transaction approval at the time.

[Source](https://openai.com/index/introducing-chatgpt-wallet)
