---
article_id: 7d4d71d056da02862d0b
source_content_hash: e03b67e1442f883d61981ec1e944455de380827d9999ced912f1f15eb572ddf6
source_summary_hash: ca56a2e7d90343129b10f235333e6a4268bba617b21d6ede7755c398e07e7f9a
generated_at: '2026-12-19T06:34:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It will initially be available to ChatGPT Pro subscribers aged 18 and
  older in the US with eligible US-issued cards.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:28+00:00'
  input_hash: 51f36c7bfbd5e460b6daf524928841b9be2912b69c75fb8fadaf4d9782fa7c7f
---

# Introducing ChatGPT Wallet

OpenAI's official blog introduces ChatGPT Wallet: users add a card once, then review each purchase's items, total, and selected card and approve it via Face ID or fingerprint. After approval, the payment network supplies a token replacing the real card number, so merchants and the agent never see actual card details, while the card's rewards and eligible dispute protections are retained. The initial rollout, via dots with American Express, Chase, Mastercard, and Visa, targets US-based ChatGPT Pro subscribers aged 18 and older with eligible US-issued cards; the blog also publishes a Commerce Partner Playbook guiding businesses on claiming merchant listings, configuring CDN/firewalls to recognize agent requests via Web Bot Auth, working with payment and fraud providers to reduce false declines, and building plugins or WebMCP tools.

## Practical use

Explains the concrete agent-payment flow (card setup, per-purchase approval, tokenization) and current availability; businesses can use the Playbook's four areas to check their sites and payment/fraud systems so agent purchases aren't wrongly blocked or declined.

## Evidence and limitations

The wallet was at the time only available in the US to ChatGPT Pro subscribers in a small rollout, and the blog describes it as early stage, with some sites and risk systems still likely to block or falsely decline agent purchases. Parameterized authorization for fully delegating purchases (spending limits, categories, time windows) is official future planning, not yet implemented.

[Source](https://openai.com/index/introducing-chatgpt-wallet)
