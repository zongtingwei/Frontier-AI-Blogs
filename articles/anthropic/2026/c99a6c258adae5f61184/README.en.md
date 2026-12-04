# Claude API Introduces Linked Billing in Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-17

The blog reports that products built on the Claude API could bill a customer's usage to that customer's Claude Platform organization without requiring an API key to be pasted. The beta covers /v1/messages and /v1/chat/completions when both the customer's and product's organizations pay Anthropic directly. Someone with the Admin or Billing role in the customer organization approves the link on an Anthropic-hosted page. The product chooses the payer for each request but may bill a customer only for requests that customer directs.

## Practical use

This helps API products evaluate customer-paid integration and settlement. Builders start by creating an OAuth app in the Claude Console and adding billing_policy to requests paid for by the customer.

## Evidence and limitations

Message Batches and billable code execution cannot bill the customer. Linked requests run in the product's organization, so its rate limits, data retention, and encryption keys apply, while customer arrangements such as IP allowlists and zero data retention do not. Customers needing HIPAA, FERPA, or customer-managed key coverage should not link. Anthropic may share the customer's name, email, organization name, and similar information with the product. If a customer-paid request cannot be billed to that customer, Anthropic refuses it instead of billing the product. Some promotional credits cannot pay, monthly spend limits are inexact and measured using list prices, customers can unlink at any time, and the beta has other unsupported features.

[Source](https://claude.com/changelog/linked-billing-beta)
