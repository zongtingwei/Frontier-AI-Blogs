# Audit log changes for select Google Meet hardware settings

Source: https://workspaceupdates.googleblog.com/2025/07/audit-log-changes-for-select-google.html

### What’s changing

Recently, we’ve made updates to the Google Meet Hardware audit logs experience. As we continue to make adjustments and remove references to outdated products (ie Chromebox), we are moving audit logs for certain settings from *Event > Chromebox for meetings device setting change* to *Event >*:

- ***Change Application Setting*** 
- ***Create Application Setting*** 
- ***Delete Application Setting***  

**![The Application Setting events](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh-3mIwzGkRgx6o63GaAGycxAP6l0zf1AbzCt0FMwrj32GcDxPzSMrdYrGDUWyXCLT4Sm5wSgDXgxBsNOSTpiTkSUW3aSHts8sszShCbVDumjel5rwc_ID01SPmocgjBzZBLZ_tYdASa75TaN2BTwoHAO2Lh4-OimcLfYaMPlwz7aMFMfkwlxkJslNrOd8/s16000/unnamed%20(8).png>)**
Specifically, these settings are:

### Device Settings:

- Release channel
- Display power saving
- Home screen
- Call phones

### Alerts:

- Alert recipients

![Example log details for Event > Change Application Setting](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjIJONammx3Qwh_FM3qORru0SWYh7tk4IZZKAj9b6BGrj6N-OSENnou2SqGhJ53eIxjcn7Ih7zBllk5-eeA6EDbCYHATyEW9NIXvle8sdfyT-_PCOm-0oWRIAPUUDV0Z6FiOe2PKG1crRls2fPqhDw0cjnr_zyXW2wkf1I9WACW4MXNbCyqb_GPKuFPk8Q/s16000/unnamed%20(9).png>)

### Additional details

Starting **August 7, 2025**, audit logs will begin to be found under (Change/Create/Delete) Application setting. While we make these updates, there will be a brief period of time where events for these settings will be logged under *Chromebox for meetings device setting change* and *Change application setting (or Create/Delete)*. Starting **August 28, 2025**, these audit logs will no longer appear under Chromebox for meetings device setting change.

### Getting started

- **Admins:** You’ll notice these changes automatically.
- **End users:** There is no end user impact or action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 7, 2025

### Availability

- This change impacts all Google Workspace customers with Meet hardware devices
