# Manage Connector Requests Through the Admin API

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-09

The post introduced Admin API support for listing an organization's connectors and connector requests, including each requester, and for approving or denying requests with an option to block a connector upon denial. Reads accept the read:connectors, read:org_audit, or read:compliance_org_data scope, while writes require write:connector_requests. Administrators can also set and remove blocks, with every API change recorded in the compliance activity feed.

## Practical use

This enables organizations to automate connector request reviews, blocking policies, and compliance recordkeeping.

## Evidence and limitations

The connector endpoints were in beta on Enterprise plans at the time, and HIPAA organizations were not included.

[Source](https://claude.com/changelog/admins-can-now-audit-connectors)
