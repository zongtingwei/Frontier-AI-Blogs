# Changes to Drive Folder and Page URL Structure

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-05-13

To improve overall performance, Google Drive moved from hash marks (#) to the HTML5 History API, so folder and page URLs no longer contain #, e.g. /drive/#folders/ABC becomes /drive/folders/ABC. Links containing hash marks would continue to work indefinitely, but the change could affect admins or employees who parse Drive URLs for the '#' symbol or use Chrome extensions relying on old-style URLs.

## Practical use

Admins and developers can check whether scripts parsing Drive URLs or extensions relying on old-style URLs need modification.

## Evidence and limitations

A 2015 change note; live on Rapid release domains with Scheduled release planned for June 9, and compatibility statements reflect that time.

[Source](https://workspaceupdates.googleblog.com/2015/05/changes-to-drive-folder-and-page-url.html)
