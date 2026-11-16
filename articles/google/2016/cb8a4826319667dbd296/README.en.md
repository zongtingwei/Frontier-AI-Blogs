# Google Drive Auditing and Reports API Improvements

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-09-22

Google improved Drive audit logs in the Admin console and the Reports API. When an external user viewed or acted on a file explicitly shared with an individual or specific group, the log began showing that user and event; external activity on a file shared publicly by link was recorded as an anonymous edit event. The Reports API also added aggregated behavior statistics for actions such as creating, editing, viewing, and trashing files. The first two features were limited to Google Apps Unlimited and Google Apps for Education customers.

## Practical use

Administrators could use more specific shared-file events to track external access and use the API to aggregate organizational Drive activity.

## Evidence and limitations

External-user identification and the public-link event enhancement were limited to the two editions named in the article. The new aggregate metrics were available only through the Reports API, and the blog did not state retention periods or accuracy.

[Source](https://workspaceupdates.googleblog.com/2016/09/better-google-drive-auditing-and.html)
