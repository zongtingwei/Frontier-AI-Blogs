# Google Drive combines data sensitivity and sharing audiences in unified protection rules

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-15

The blog introduced unified Google Drive data protection rules, combining previously separate trust rules and DLP conditions to evaluate file sensitivity and sharing audiences within one rule. Administrators could identify content through classification labels or DLP conditions and restrict sharing by organizational unit, group, or domain, with three modes: block all external sharing, allow sharing only with specified audiences, or block sharing with specified audiences.

## Practical use

The feature could support content-sensitive sharing boundaries, such as restricting external sharing of sensitive files or allowing access only for designated departments and external domains.

## Evidence and limitations

The source described configuration capabilities without measured reductions in insider risk or data exfiltration. Administrators needed to select Google Drive and “block sharing” in data protection rules, with no user settings; announced eligibility covered Enterprise Standard/Plus, Education Standard/Plus, Enterprise Essentials, and Frontline Standard/Plus. A gradual rollout was scheduled from September 14, 2026, with up to 15 days for visibility.

[Source](https://workspaceupdates.googleblog.com/2026/09/set-up-sharing-boundaries-for-google-Drive-with-unified-data-protection-rules.html)
