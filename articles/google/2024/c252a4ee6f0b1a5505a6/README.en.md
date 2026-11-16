# Selected App Access Controls Can Be Applied by Organizational Unit

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-13

Google Workspace administrators can now configure selected App Access Control policies at the organizational-unit level, whereas the settings previously applied only at the domain level. The supported controls cover behavior for unconfigured third-party apps, whether internal apps may access restricted Workspace APIs, and custom messages shown when blocked apps cannot be accessed. For education editions, the setting for user requests to access unconfigured apps can also be configured by OU.

## Practical use

Administrators can apply more specific third-party and internal app access policies to different organizational units, avoiding unnecessarily broad domain-wide settings and supporting OU-level handling of unconfigured-app requests in education environments.

## Evidence and limitations

The update covers only the AAC policies listed in the post and does not imply that every access-control setting is OU-scoped. It was gradually rolled out to all Workspace customers, and the post reports no independent security or false-blocking evaluation.

[Source](https://workspaceupdates.googleblog.com/2024/03/organizational-unit-level-app-access-controls.html)
