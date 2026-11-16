# Adding Trusted Types to Google Workspace

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-02-23

The blog describes using Trusted Types in Google Docs, Sheets, Slides, Forms, Sites, Jamboard, Drawings, Drive, and Calendar to add protection around DOM APIs. The enforcement mode requires third-party extensions to use typed objects instead of strings when assigning DOM API values, and adds a Trusted Types directive to the Content Security Policy. The post records a pause for some services in April 2023 and full rollout in August 2023.

## Practical use

Developers can inspect Chrome extensions that modify DOM APIs and prepare them by removing violating code, using a library, or creating a Trusted Types policy.

## Evidence and limitations

The post describes a client-side security mechanism and rollout process rather than independently measured security outcomes. It says accessibility devices are unchanged, while third-party extensions still require compliance checks.

[Source](https://workspaceupdates.googleblog.com/2023/02/trusted-types-in-google-workspace.html)
