# Additional functionality for the Apps Script Integrated Development Environment (IDE) Script Editor

Source: https://workspaceupdates.googleblog.com/2022/04/apps-script-integrated-development-enviornment-improvements.html

### What’s changing

In December 2020, we announced a [redesign of the Integrated Development Environment (IDE) for Google Apps Script](<https://workspaceupdates.googleblog.com/2020/12/google-apps-script-ide-better-code-editing.html#:~:text=Environment%20(IDE)%20for-,Google%20Apps%20Script,-.%20The%20new%20IDE>). The modern and simplified development experience makes it quicker and easier to build solutions that make Google Workspace apps more useful for your organization.

We’re now adding several new features to the IDE to help achieve functional parity with the legacy IDE experience. These features are:

- Script Properties
- Add-on Testing
- Time Zone Setting
- Rhino Debugging

See below for more information.

### Who’s impacted

Admins and developers

### Why it’s important

Apps Script is a rapid application development platform that makes it fast and easy to create custom business solutions that integrate with Google Workspace and that increase the power of apps including Calendar, Docs, Drive, Gmail, Sheets, and Slides. For more information, see the original announcement on the [Workspace Updates Blog](https://workspaceupdates.googleblog.com/2020/12/google-apps-script-ide-better-code-editing.html).

This launch ensures Apps Script users can utilize the legacy features in the new environment:

- **Script Properties:** Allows you to store simple data in key-value pairs scoped to one script. Script properties are typically used to store developer configuration data. The new IDE has now integrated the interface to edit, delete and create up to 50 new script properties.
- **Add-on Testing:** Allows add-on developers to test their add-ons before publishing them broadly.
- **Time Zone Setting:** Allows you to update the time zone of the script and its executions.
- **Rhino Debugging:** Adds the ability to debug Rhino subroutines on V8 debugger, without migrating to V8. If the code is not V8 compatible, users will get a warning message.

### Getting started

- **Admins and developers:** This feature will be ON by default for all users using the new IDE experience. Use our developer documentation to [learn more about working with Apps Script](https://developers.google.com/apps-script), [setting a time zone for a project](https://developers.google.com/apps-script/guides/projects#set_the_time_zone_for_a_project), [adding script properties](https://developers.google.com/apps-script/guides/properties#add_script_properties), [testing add-ons](https://developers.google.com/apps-script/add-ons/how-tos/testing-editor-addons), and [using the debugger](https://developers.google.com/apps-script/guides/support/troubleshooting#use_the_debugger_and_breakpoints).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on April 13, 2022

### Availability

- Available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, and Enterprise Plus, as well as G Suite Basic, Business, Education, Enterprise for Education, and Nonprofits customers
