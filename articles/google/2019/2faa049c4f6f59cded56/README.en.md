# New G Suite OAuth API Activity Reporting

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-06-05

The blog announces a new “Activity” event in OAuth Token Audit Activity Events in the Reports API and Admin console. It shows how second- and third-party apps use granted G Suite OAuth API tokens, while a new Scope_data parameter in Authorize and Revoke events enables filtering by granted OAuth scope and product bucket. The event is triggered when an application calls a Google Product API on a user’s behalf, and organizations with many apps may see a large increase in log traffic.

## Practical use

Administrators can retrieve activity through Activities.list() with applicationName=token or through Admin console Reports > Audit > Token, then identify called API methods and filter exposure by authorization scope.

## Evidence and limitations

The feature was limited to specified G Suite Enterprise, Enterprise for Education, Drive Enterprise, and Cloud Identity Premium editions. The blog warns that organizations with many apps may see substantially more events but provides no false-positive rate, audit-effectiveness measure, or risk-reduction data.

[Source](https://workspaceupdates.googleblog.com/2019/06/new-g-suite-oauth-api-activity-reporting.html)
