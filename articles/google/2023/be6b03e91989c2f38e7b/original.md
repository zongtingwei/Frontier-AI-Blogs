# Set expirations for files in shared drives using Google Drive API

Source: https://workspaceupdates.googleblog.com/2023/05/set-expirations-for-files-in-shared-google-drives.html

### What’s changing

Last year, we announced the ability to [set expiring access when sharing files in My Drive](http://workspaceupdates.googleblog.com/2022/10/expiring-access-controls-google-drive.html). To expand upon this, we’re adding the option to set expirations on files that reside in [shared drives](https://support.google.com/a/users/answer/7212025?hl=en) using the [Google Drive API](https://developers.google.com/drive/api/guides/about-sdk).

Specifically, developers will now be able to fully control file expirations via the API (creating, reading, updating, deleting), and users will be able to see, but not edit file expirations in the sharing dialog.

![Set expirations for files in shared drives using Google Drive API](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi9i4xUpsAk3DW4DP6POjFwEzBzcjgZcJkm2EAavenLKpmE4f9mDNm9Ufy0Tcdfh_558mdfn9c3NPgwNxxQyJj4Z3gmJKrUlhtnetDGgGei9OGe67eaq3zp7HGlY0_zSw1bqJDJNX9nmK4fE9JVW8Nk8cKAvQsOu9DWwBJ1ZedI2mgE0-LgWyPEoofk/s16000/Set%20expirations%20for%20files%20in%20shared%20drives%20using%20Google%20Drive%20API.png)

### Getting started

- **Admins:** There is no admin control for this feature.
- **Developers:** Visit the Help Center to learn more about [setting an expiration date for file access](https://support.google.com/a/users/answer/9308784?hl=en).
- **End users:** This feature will be ON by default and cannot be disabled. If an expiring access has been set by a developer in your domain, you will automatically see it in the sharing dialog.

### Rollout pace

- This feature is available now.

### Availability

- Available to Google Business Standard, Business Plus, Enterprise Essentials, Enterprise Essentials Plus, Enterprise Standard, Enterprise Plus, Education Fundamentals, Education Standard, the Teaching and Learning Upgrade and Education Plus customers
- Not available to Essentials Starter, Business Starter, Frontline Starter, Frontline Standard, and Nonprofits
- Not available to users with personal Google Accounts
