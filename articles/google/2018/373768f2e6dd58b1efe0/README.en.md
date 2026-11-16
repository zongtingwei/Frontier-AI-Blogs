# More control over which Apps Script projects can run in an organization

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-08-02

The blog introduces two additional controls in the G Suite API permissions settings in the Admin console. Administrators could restrict projects requesting high-risk Apps Script Runtime scopes such as UrlFetch and Container UI, and projects requesting Apps Script API scopes such as managing projects and deployments, while allowing approved connected apps through whitelisting.

## Practical use

Organizations could use these controls to narrow access to high-risk permissions for Apps Script projects, App Maker apps, add-ons, and related cloud projects, reducing the scope in which unapproved projects could run.

## Evidence and limitations

The settings govern projects requesting specified OAuth scopes and do not amount to blocking every script. The feature was for administrators, and the original provided no default-policy details or measured security effect.

[Source](https://workspaceupdates.googleblog.com/2018/08/apps-script-projects.html)
