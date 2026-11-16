# New setting for content managers to modify shared drives now on by default 

Source: https://workspaceupdates.googleblog.com/2023/02/allow-disallow-content-managers-share-folders-default-setting.html

### What’s changing

[Last December](https://workspaceupdates.googleblog.com/2022/12/allow-disallow-content-managers-share-folders.html), we announced an upcoming

[shared drive setting](https://support.google.com/a/users/answer/9310251?hl=en&ref_topic=9298590)for content managers to modify shared drives. Starting today, all content managers will have the ability to share folders by default, in addition to their current capabilities of editing, reorganizing, and deleting shared drive content.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZ36kPp8RDF6S8Tlrb7gZw3wjU3Xupt7t7hAs8BYbrhIZVC8EEUCfxbtOguSf75q013GyMQmJcPQbn2-qj6CS6b4woftAfpGAJtzNzqyTkMDkDSF1kjIh8JsIP0I6W8U80aVulUGEURi-dEVlzpGY3qsKJyLp3T4_TCs8XdRhujQk3FKMEjQNCKkII/s16000/modify%20shared%20drives%20after.png)

### Who’s impacted

Admins, developers, and end users

### Why it matters

Enabling content managers to share folders is a highly requested feature that will help organizations better manage access to their data.

### Additional details

Only newly created shared drives will automatically inherit the new default setting based on the admin preferences. All existing shared drives will keep the old behavior, and can be updated as needed.

We’re also introducing a new [Drive API](https://developers.google.com/drive/api/v3/reference/drives) method that allows developers to update the new setting for content managers to modify shared drives programmatically. For example, if you wanted to change the setting for a large number of your existing shared drives in bulk, you could write and run a script to do so or use the [GAM command line tool](https://github.com/taers232c/GAMADV-XTD3/wiki/Shared-Drives#update-shared-drive-settings).

### Getting started

- **Admins:**
- This setting is currently ON by default. To disable the setting for content managers to share folders, g*o to the "Sharing settings" in the Drive and Docs section of the Admin Console > scroll to the "Shared drive creation" section > change the "Allow content managers to share folders" setting to OFF.* 
- Visit the Help Center to learn more about [managing shared drives as an admin.](https://support.google.com/a/answer/7662202?hl=en&ref_topic=7337266)
- **Developers:** Visit the Drive developer documentation to learn more about the [Introduction to Google Drive API](https://developers.google.com/drive/api/guides/about-sdk).
- **End users:** Visit the Help Center to learn more about [shared drives](https://support.google.com/a/users/answer/9310351?hl=en&visit_id=638024802193198774-1643388394&ref_topic=9298590&rd=1).

### Rollout pace

**Shared drive setting**

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting in February 13, 2023

**Drive API**

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting in February 13, 2023

### Availability

- Available to Google Workspace Essentials, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Fundamentals, Education Plus, Education Standard, the Teaching and Learning Upgrade, and Nonprofits, as well as legacy G Suite Business customers
- Not available to Google Workspace Business Starter, Frontline, and legacy G Suite Basic customers
- Not available to users with personal Google Accounts

### Resources

### Roadmap

- This feature was listed as an [upcoming release.](https://support.google.com/a/table/7539891)
