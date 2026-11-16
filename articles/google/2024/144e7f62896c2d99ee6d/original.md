# Now generally available: Import and convert sensitive Excel files into client-side encrypted Google Sheets

Source: https://workspaceupdates.googleblog.com/2024/02/import-convert-excel-files-into-client-side-encrypted-google-sheets-now-generally-available.html

### What’s changing

You can now import and convert sensitive Excel files into Google Sheets with client-side encryption. When collaborating with external and internal stakeholders, you may find yourself working across both Google Sheets and Microsoft Excel. This update keeps your work moving by layering interoperability on top of the privacy [benefits of client-side encryption](https://workspaceupdates.googleblog.com/2022/08/client-side-encryption-for-google-meet.html): users are in direct control of their encryption keys and the identity service that they choose to authenticate for those keys.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgA4PsBpt6Mnx6I805d59fIaX3EnsgvSl9-uGQEP0PgCh1rcobu8b6KNMxkfvFXz52GSEJ_EPKAuUEtL86WZf9iHdhFEzr4udTXrMBoa0FXVijQEjygHcB3qi5mz-YQylOfwDF5K1pgkVFazeEHmODh1jvifH9P3u4MNxVYgl7iMLQRjTwFuyyCQr8c24c/s16000/csega.png)

This feature was [previously announced](https://workspaceupdates.googleblog.com/2023/08/import-convert-excel-files-into-client-side-encrypted-google-sheets.html) in August 2023 as part of an open beta.

### Additional details

With this release:

- You can only import .xslx Excel file types.
- Additional Excel and tabular file types are not supported.
- During import, unsupported Excel features in Sheets will be ignored.
- The maximum file size is 100MB.
- The maximum number of cells that can be imported is 10 million.

### Getting started

- **Admins:** Client-side encryption can be enabled at the domain, OU, and Group levels (*Admin console > Security > Access and data control > Client-side encryption*). Visit our Help Center to learn more about [client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:** If client-side encryption is enabled by your admin, use our Help Center to learn more about [working with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs?p=add_encryption).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on February 26, 2024

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers
