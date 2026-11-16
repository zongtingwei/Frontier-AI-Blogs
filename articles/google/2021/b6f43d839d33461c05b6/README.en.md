# Directly Open Office Files for Editing from Shared Links

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-08-02

The blog introduced a Google Drive update: compatible Microsoft Office files stored in Drive would open directly in Google Docs, Sheets, or Slides when accessed through shared links, instead of first opening in preview mode. The change was intended to help users begin editing and collaborating faster, and it also updated the alternateLink and webViewLink fields for shared links in the Google Drive API. The feature was enabled by default for end users and had no separate admin control.

## Practical use

Teams collaborating on Office files through shared links could use this to remove the preview step, while integrations using the Google Drive API could review handling of the updated link fields.

## Evidence and limitations

This is the 2021 official blog’s description of the rollout and does not provide additional tests of editing performance, collaboration outcomes, or file-type compatibility. Visibility depended on a gradual domain rollout, and the blog stated availability for Google Workspace and G Suite Basic and Business customers.

[Source](https://workspaceupdates.googleblog.com/2021/08/directly-open-office-editing-from.html)
