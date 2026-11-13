# Claude Duet Safety, Privacy, and Security

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-23

The article describes how Claude Duet, in research preview, sets protections for continuously running, cross-account delegated tasks: important operations require approval, independent classifiers check action intent and outbound sensitive information, and some operations remain prohibited even when approved. Passwords, tokens, and browsers are isolated from the model, and users can view tasks, manage connections, and reset memory. Disconnecting an app does not automatically clear remembered information, and the company acknowledges that sensitive information detection still produces false negatives and false positives.

## Practical use

Suited to evaluating a personal agent's authorization boundaries, credential isolation, and privacy management, and to informing the design of approval workflows and post-disconnection data cleanup mechanisms.

## Evidence and limitations

This is an official description of architecture and testing, without quantitative results such as attack success rates or false positive rates. Some testing was still ongoing, and 1Password login was only a future plan at the time.

[Source](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security)
