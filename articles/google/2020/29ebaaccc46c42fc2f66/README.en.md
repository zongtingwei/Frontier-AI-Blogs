# Google Drive expands shortcuts and improves file placement

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-08-26

The blog describes changes that stop some actions from creating multiple file locations: Shift+Z on files creates shortcuts, and ownership transfers either preserve the existing location or move the file to the new owner’s My Drive when necessary. Google also planned an automatic 2021 migration that would keep one location, replace other locations with shortcuts, and place files whose last location was removed in the owner’s My Drive.

## Practical use

Useful for standardizing shared Drive structures, reducing duplicate locations and apparently lost files, and preparing automation that depends on Drive API shortcut behavior.

## Evidence and limitations

The multi-location migration had not started and was planned for 2021 with advance notice; an automatic heuristic would determine locations. The described behavior and API timing reflect the 2020 announcement and may not represent current behavior.

[Source](https://workspaceupdates.googleblog.com/2020/08/expanding-shortcuts-google-drive.html)
