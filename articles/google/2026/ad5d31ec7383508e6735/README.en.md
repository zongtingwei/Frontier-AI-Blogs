# Workspace Studio adds per-step approvals, Gmail label triggers, and webhook headers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-14

The blog introduced per-step approvals, custom Gmail label triggers, custom HTTP webhook headers, and infinite scrolling on the Google Workspace Studio Approvals page. Enabling the off-by-default “My approval required” toggle added a badge, paused an action, and overrode auto-approval; each webhook step supported up to 50 static plaintext header rows, with values encrypted at rest and excluded from execution activity and error logs, while approval cards showed the URL and effective headers. Custom Gmail labels appeared alphabetically below built-in labels, but flows triggered only when a Gmail filter automatically applied a label as a new message arrived.

## Practical use

Teams could keep routine steps automated while reviewing external emails, key record updates, or external endpoint calls, reuse Gmail filtering, and connect to internal or third-party APIs requiring authentication headers or custom metadata.

## Evidence and limitations

Manually labeling an existing email did not trigger a flow. Header fields did not support dynamic variables, blank rows were removed on save, and the last value won for duplicate keys. Most features inherited existing Studio policies without new admin controls, while webhooks remained subject to existing admin settings and URL allowlists that were off by default. The updates were marked available at the time for the listed Business, Enterprise, and Education editions and the Google AI Pro for Education, Teaching and Learning, Google AI Ultra for Business, and AI Expanded Access add-ons.

[Source](https://workspaceupdates.googleblog.com/2026/12/more-control-over-workspace-studio-flows-with-per-step-approvals-custom-Gmail-label-triggers-and-webhook-headers.html)
