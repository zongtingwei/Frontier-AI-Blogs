# Additional Functionality for the Apps Script Integrated Development Environment Script Editor

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-13

The redesigned Google Apps Script IDE added four features to approach parity with the legacy IDE: Script Properties, Add-on Testing, Time Zone Setting, and Rhino Debugging. The new editor can create, edit, and delete up to 50 script properties, test add-ons, set the script and execution time zone, and debug Rhino subroutines in the V8 debugger; incompatible code produces a warning.

## Practical use

Useful for Apps Script admins and developers moving to the new IDE while retaining script configuration, add-on testing, time-zone management, and legacy Rhino-debugging workflows.

## Evidence and limitations

Rhino debugging is compatibility support in the V8 debugger and does not mean the code has been migrated to V8; incompatible code still generates a warning. The features were enabled by default but rolled out gradually, and the blog provides no coverage or migration-success measurements.

[Source](https://workspaceupdates.googleblog.com/2022/04/apps-script-integrated-development-enviornment-improvements.html)
