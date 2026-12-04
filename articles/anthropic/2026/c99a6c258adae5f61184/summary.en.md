---
article_id: c99a6c258adae5f61184
source_content_hash: 14e3cf668f08dd61f6ada2c03167d9af360aaebfae1543d5c6a2a0da34052bec
source_summary_hash: 408a8be443aa04e7aa661f7a9fe5cce33b5bcd392b656bf12ac71999a50e864f
generated_at: '2026-12-04T12:16:04+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Linked requests run in the product's organization, so its rate limits
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:04+00:00'
  input_hash: 92c75da68b5b124dd8aaa76900ca845915169a5de99402111228795c08d7e988
---

# Claude API Introduces Linked Billing in Beta

The blog reports that products built on the Claude API could bill a customer's usage to that customer's Claude Platform organization without requiring an API key to be pasted. The beta covers /v1/messages and /v1/chat/completions when both the customer's and product's organizations pay Anthropic directly. Someone with the Admin or Billing role in the customer organization approves the link on an Anthropic-hosted page. The product chooses the payer for each request but may bill a customer only for requests that customer directs.

## Practical use

This helps API products evaluate customer-paid integration and settlement. Builders start by creating an OAuth app in the Claude Console and adding billing_policy to requests paid for by the customer.

## Evidence and limitations

Message Batches and billable code execution cannot bill the customer. Linked requests run in the product's organization, so its rate limits, data retention, and encryption keys apply, while customer arrangements such as IP allowlists and zero data retention do not. Customers needing HIPAA, FERPA, or customer-managed key coverage should not link. Anthropic may share the customer's name, email, organization name, and similar information with the product. If a customer-paid request cannot be billed to that customer, Anthropic refuses it instead of billing the product. Some promotional credits cannot pay, monthly spend limits are inexact and measured using list prices, customers can unlink at any time, and the beta has other unsupported features.

[Source](https://claude.com/changelog/linked-billing-beta)
