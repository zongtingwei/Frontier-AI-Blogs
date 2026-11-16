# Import and convert sensitive Excel files into client-side encrypted Google Sheets

Source: https://workspaceupdates.googleblog.com/2023/08/import-convert-excel-files-into-client-side-encrypted-google-sheets.html

### What’s changing

Launching in open beta, you can now import and convert sensitive Excel files into Google Sheets with [client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486). Your encrypted Excel file won’t be changed, even as you change the encrypted Sheets file.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiccJLPJU-3waXC2c8bqJuTGljekiEfPPHP8UyQx7KFPvNjanSkBy-M8EAiei6e9sPVbe_n_N5j1rpGdhDAN4PVTuIURln2CpMDPvcgQZftyt0WIUwY0HlpNSl9rvZ2cO31lO1V0hfQWZaSgYh3ctW8CHU6wucP7k7EfpK2hFbRJ4RBOc-rBGZ2Y6rA1iA/s16000/unnamed.png)

*In Google Sheets, navigate to File > Import.*

### Additional details

With this release:

- You can only import encrypted .xslx Excel file types.
- Additional Excel and tabular file types are not supported.
- During import, unsupported Excel features in Sheets will be ignored.
- The maximum file size is 20MB.
- The maximum number of cells that can be imported is 5 million.

### Getting started

- **Admins:** Client-side encryption can be enabled at the domain, OU, and Group levels (*Admin console > Security > Access and data control > Client-side encryption*). Visit our Help Center to learn more about [client-side encryption](https://support.google.com/a/answer/10741897?hl=en&ref_topic=10742486).
- **End users:** If client-side encryption is enabled by your admin, use our Help Center to learn more about [working with encrypted files in Drive, Docs, Sheets & Slides](https://support.google.com/docs?p=add_encryption).

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 1, 2023

### Availability

- Available to Google Workspace Enterprise Plus, Education Standard and Education Plus customers
