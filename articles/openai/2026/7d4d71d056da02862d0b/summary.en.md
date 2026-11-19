---
article_id: 7d4d71d056da02862d0b
source_content_hash: 567265cab4ace01f8bc47743e67b042fff56ff3f3e5933b3ace44a9ed161240e
source_summary_hash: f71e7b759e5efdf1274f07d8b8b6740788be40b9f0cfee29e783ae6a754ab250
generated_at: '2026-11-19T03:46:14+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It’s the first wallet that lets agents pay without access to users’
  actual card details
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:47:00+00:00'
  input_hash: e1ee7dca086cd9b78daea6e28721dd0f906152bc6f4d3b4229f0bb5a519c99d6
---

# Introducing ChatGPT Wallet

OpenAI introduced ChatGPT Wallet, a wallet that lets AI agents complete payments without access to users' actual card numbers. After adding a card once, users approve each purchase via Face ID or fingerprint, and the payment network then issues a token in place of the real card number. The product was built with American Express, Chase, Mastercard, and Visa, launched initially for US ChatGPT Pro subscribers aged 18+ via dots, and was released alongside a Commerce Partner Playbook guiding merchants on adapting to agent access and payments.

## Practical use

Explains the technical implementation of agentic payments (payment tokens, per-purchase approval, preserved card rewards and dispute protection) and gives concrete merchant-side guidance: claim business listings, configure CDN/firewalls to recognize Web Bot Auth signed requests, work with fraud-prevention providers to reduce false declines, and extend agent capabilities via plugins or WebMCP tools.

## Evidence and limitations

The post is an official announcement; at launch the product was limited to US ChatGPT Pro subscribers with eligible US-issued cards. The blog itself notes some sites may mistakenly block agent purchases and that agent commerce is still early; availability and features should be checked against official updates.

[Source](https://openai.com/index/introducing-chatgpt-wallet)
