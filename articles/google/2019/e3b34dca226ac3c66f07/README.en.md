# Apps Script projects brought under GCP resource hierarchy for admin control

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-05-16

The blog describes a change in how Apps Script manages GCP projects: new Apps Script projects' associated GCP projects will now live under a new system-gsuite > apps-script folder at the organization root, making them governed by IT admins' organization policies. Developers no longer need to visit the Cloud Console to enable Google APIs, as enabling in the Apps Script editor suffices.

## Practical use

IT admins can centrally govern Apps Script projects, such as restricting ACL domains for Cloud projects, specifying restricted APIs, and blocking creation of new GCE instances; internally created projects also stop being labeled 'risky' in Google Security Checkup.

## Evidence and limitations

The change applies to newly created projects only; organizations without defined organization policies gain no automatic controls; the feature was already available on Rapid and Scheduled Release domains at launch.

[Source](https://workspaceupdates.googleblog.com/2019/05/more-control-apps-script-policies-google.html)
