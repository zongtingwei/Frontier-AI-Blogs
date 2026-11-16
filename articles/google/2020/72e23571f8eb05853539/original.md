# Create pointers to any file or folder in Google Drive with shortcuts

Source: https://workspaceupdates.googleblog.com/2020/03/shortcuts-for-google-drive.html

### What’s changing

Last year, we announced a
[beta for shortcuts in Google Drive](https://gsuiteupdates.googleblog.com/2019/08/drive-shortcuts-beta.html). This feature is now generally available and has started rolling out to all G Suite customers and users with personal Google Accounts.

Shortcuts in Drive make it easier to organize content and point users to relevant information and files across various drives.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh1nsE7Pv2_pV55PSBRGLYXzzU2TnUbVgyyHdbx7meLU0uwgpadQHw79KZsEmTKfOSy9zco5hyphenhyphen4TttM3q8BMnCN9mx4Oay4GXxUSf8zSNfocbO8kWybF1e1J5rknIBQVga30eGm2giKByo/s640/shortcuts.gif)

### Who’s impacted

Admins, end users, and developers
### Why you’d use it

Shortcuts are pointers to content that can be stored in another folder or drive, a shared drive, or an individual user's “My Drive.”

For example, Paul, a marketing manager, creates a “Marketing Strategy” document and shares it with the sales team. Greta, the sales manager, can now create a shortcut to the document in the “Sales” shared drive, enabling everyone on the sales team to quickly and easily access the file.

### Additional details

**Shortcut visibility and sharing permissions**

Shortcuts are visible to anyone who has access to the folder or drive containing the shortcut. Even if someone can see the shortcut, however, they can only open it if they have the appropriate access to the original file or folder.

**Simplifying how files and folders appear in multiple locations**

In order to create a consistent experience for managing and viewing reference files across Drive, we’ve changed the “Add to My Drive” option to “Add shortcut to Drive.”

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgzx38LdHrvV8EaKvZ2Qar4nnMxpK7M8pIG3aqXW7g1QrWUv2nIsIV8-79aXuUAciwLQcW23-E0mVMszJzIA2J6frBmsjXlsgHVdJ9GWqIxhhIpNFzDpYD-24uxL8Q8_ppwU8FOTfQ-bw0/s640/shortcuts+2.png)

**Changes to Drive’s folder structure and sharing model starting September 30**

Starting September 30, 2020, it will no longer be possible to place a file in multiple folders in My Drive, including via the Drive API. Going forward, every file will live in a single location.

After September 30, 2020, all files already living in multiple locations in My Drive will gradually be migrated to shortcuts.

No admin or end user action is required. We recommend developers

[read more about this and other Drive API changes on the Cloud blog](https://cloud.google.com/blog/products/g-suite/simplifying-google-drives-folder-structure-and-sharing-models).

### Getting started

- **Admins:** No action required.
- **End users:** This feature is available by default. Use our Help Center to learn more about [using shortcuts in Google Drive](https://support.google.com/drive/answer/9700156).
- **Developers:** Use this article in the Help Center to learn more about [creating and managing shortcuts in Google Drive](https://support.google.com/drive/answer/9700156). To learn more about the upcoming changes to the Drive folder structure and sharing model, [see this article on the Cloud blog](https://cloud.google.com/blog/products/g-suite/simplifying-google-drives-folder-structure-and-sharing-models).

### Rollout pace

Drive Web
- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout starting on March 26, 2020
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout starting on April 15, 2020

Drive Android/iOS

- Gradual rollout starting on March 26, 2020. Requires app version 2.20.10 and up for Android and 4.2020.08 and up for iOS

Drive File Stream

- This feature is already available and requires app version 37.0 and up

Backup and Sync

- This feature is already available and requires app version 3.46 and up

### Availability

- Available to all G Suite customers and users with personal Google Accounts

### Resources

- [Cloud Blog: Simplify Google Drive’s folder structure and sharing models](https://cloud.google.com/blog/products/g-suite/simplifying-google-drives-folder-structure-and-sharing-models) 
- [Developer documentation: Shortcuts](https://developers.google.com/drive/api/v3/shortcuts) 
- [Google Vault Help Center: Set retention rules for Drive](https://support.google.com/vault/answer/7657465#files) 

### Roadmap

- This feature was listed as an [upcoming G Suite release](https://support.google.com/a/table/7539891).
