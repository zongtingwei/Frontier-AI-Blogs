# Carvana turns Slack alerts into production fixes with Claude Tag

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Carvana replaced two generations of in-house Slack bots with Claude Tag, giving team-specific configuration packs and restricted identities access to code, tickets, and data warehouses so alerts could be driven through root-cause analysis, pull requests, human review, and deployment. Teams also automatically compare each release against a log baseline from the hour before shipping, and check pipelines and feature flags hourly. The case reports a 56% drop in alert volume for the retail science channel and 65% faster answers for the wholesale platform team.

## Practical use

A concrete reference for designing Slack-based collaborative operations flows, including per-team permission isolation, version-controlling troubleshooting rules, and keeping human review inside automated investigation and fix pipelines.

## Evidence and limitations

Efficiency and alert reductions are self-reported in a company case, without full measurement periods, sample sizes, or controlled designs; the wholesale platform trial is described with only five cases over two weeks, so results for other teams or unreviewed fixes cannot be guaranteed.

[Source](https://claude.com/customers/carvana)
