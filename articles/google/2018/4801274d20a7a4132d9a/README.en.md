# Email Settings API Scheduled to Shut Down on October 16, 2019

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-10-10

Google reiterated that the Email Settings API in the Admin SDK was scheduled to be shut down on October 16, 2019, after which all API requests would fail. It recommended migrating to the Gmail API, which replaced most endpoints, including Gmail delegation settings. At that time, Web Clips and General Settings had no Gmail API replacements, while a Language Settings replacement was planned for the first quarter of 2019.

## Practical use

Developers maintaining legacy administrative integrations could use the migration guide to move to the Gmail API and identify automation still dependent on deprecated endpoints.

## Evidence and limitations

The post specifically states that Web Clips and General Settings had no replacement and that Language Settings replacement was only planned. These timelines and capabilities are reported as they stood at the time.

[Source](https://workspaceupdates.googleblog.com/2018/10/email-settings-api-shutdown.html)
