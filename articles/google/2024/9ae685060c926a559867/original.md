# New file picker method for pre-selecting Google Drive files coming soon

Source: https://workspaceupdates.googleblog.com/2024/11/new-file-picker-method-for-pre-selecting-google-drive-files.html

### What’s changing

Today, Google Drive developers rely on the [drive.file](https://developers.google.com/drive/api/guides/api-specific-auth#benefits) scope and the Google Picker API to optimize user experience and safety when creating their applications.

To make it faster and easier for users to provide applications access to specific Drive files, the [Google Picker API](https://developers.google.com/drive/picker/guides/overview) will introduce a new method to the [Class DocsView](https://developers.google.com/workspace/drive/picker/reference/picker.docsview)  called [*setFileIds(fileIds)*](https://developers.google.com/drive/picker/reference/picker.docsview.setfileids). This method lets application developers present users with a picker that is pre-navigated to the specified file IDs the application is seeking access to, allowing faster consent for your users and a more continuous experience for your application.

### Getting started

- **Admins:** There is no admin control for this feature.
- **Developers:** If you have a user interaction such as a chat interface where a user already provided the FileId that they want to open using your application, you can now provide that FileId via the View class and Google will prompt the user to grant you OAuth access directly to that file or files.
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on January 20, 2025

### Availability

- Available to all Google Workspace customers and Workspace Individual Subscribers
