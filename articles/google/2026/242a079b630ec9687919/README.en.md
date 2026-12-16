# Expanded nested filtering for Google Workspace log events in the Admin console

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-15

The blog introduced expanded nested filtering for applicable log data sources in the security investigation tool and the audit and investigation tool, through both the linear filter and the condition builder. Administrators can filter using four attribute groups: network info, resources, actor application info, and user device info. The new network info filter supports IP ASN, region code, and subdivision code, helping isolate suspicious activity linked to particular network regions, OAuth applications, resources, or managed and unmanaged devices. Full rollout to Rapid Release and Scheduled Release domains was scheduled to begin on December 15, 2026, with feature visibility taking one to three days.

## Practical use

Administrators can combine network, application, resource, and device conditions to narrow events across Workspace services during security investigations. There is no separate admin control: after rollout, the filters automatically appear in the filter menu and condition builder for applicable data sources, with no end-user setting or impact.

## Evidence and limitations

The feature is limited to Google Workspace editions eligible for Audit Log; the security investigation tool and classification labels are available only for select editions. Classification label filters remain limited to Drive and Gmail, Resource relation remains view-only, and each attribute group applies only to the data sources listed in the original post.

[Source](https://workspaceupdates.googleblog.com/2026/12/expanded-nested-filtering-across-google-Workspace-log-events-in-the-Admin-console.html)
