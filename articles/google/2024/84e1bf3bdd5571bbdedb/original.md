# Available in open beta: migrate messages from Microsoft Teams to Google Chat

Source: https://workspaceupdates.googleblog.com/2024/12/open-beta-migrate-microsoft-teams-messages-to-google-chat.html

### What’s changing

Beginning today, we’re expanding our data migration experience to include the ability for Google Workspace admins to migrate conversations from channels in Microsoft Teams to spaces in Google Chat, making it easier for organizations to onboard and deploy Chat.

This can be done within the Admin console in a [few steps](https://support.google.com/a/answer/15009958?hl=en&ref_topic=15316138&sjid=128085919381446000-NA):

- First, connect to your Microsoft account.
- Then, upload a CSV of the teams from where you want to migrate the messages. You can specify the source to destination identity mapping by uploading a CSV of the email ID’s from source to target.
- You can only migrate data to accounts of [existing users](https://support.google.com/a/answer/179832) with a [user license](https://support.google.com/a/answer/6309862) and the Google [Chat service turned on](https://support.google.com/a/answer/182442). Visit our [Help Center](https://support.google.com/a/answer/15009958?hl=en&ref_topic=15316138&sjid=128085919381446000-NA#zippy=%2Cstep-create-a-list-of-teams-to-migrate%2Cstep-create-upload-an-identity-map-if-required) for more details.
- Next, you’ll enter the starting date for messages to be migrated from Teams. Then you can begin your data migration.
- Finally, you’ll complete the migration by making migrated spaces, messages and related conversation data available to Google Workspace users (see our [Help Center](https://support.google.com/a/answer/15011136?hl=en&ref_topic=15316138&sjid=10487778418535186621-NA) article for specific details on supported data types).

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjP-g6TyI15P89iExWHxx92RnNzF-E1Q2XwrhF85Jamt1obeN_SO2bO7r_dKnYLsA-2u4UYvSmWdw7Kn_MFCW9WIGnv_ozrsGF94MOAI_Z4CbBcseBXosuLuAsVpZ3Kod1OdxvQV6HUxtSjwx_r9h7WsXVepSA2TBBIJeGMGPtiuwk-4fQfFlff1N05f08/s16000/unnamed%20(2).png>)

*Starting a chat migration in the admin console*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhbCizJov6H2rCLnvek3fPOMR43SQ4ApeQGNcYUIdT5pegyRNIKKkixJj6l_ErHoBqo5vXcRIRYM4lWQ3NBtNgDjry52XCy-2H-GYooFG9kAjFLlNf5MofHLDI-ToavD0N-dPd5fZv6q3ToxSnGm5sFoXj7MSYgHPQM3BySmzEk_UvRbICxpZwDP4I0FDs/s16000/unnamed%20(3).png>)

*When a migration starts, the UI displays a visual report that breaks down tasks with individual progress bars for tasks that are successfully completed, skipped, failed or have warnings.*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgDd2aKwY8F7cpYSZwkm8nU1tf4YGxyLiWsB8kiT4bw1rvSQjBUsnFw7OPbPT_zI_mlbDwNNiU9zeM2EzjXSYN_ZxXRg4qWd6HwKs4CtnQp60gmXgm_jj9C_TmmfWvaf4RaWNYb2nS3hSIC2cgydyRegiuTGUGBzl2GIamBFaH7X5VYVYGviZDioLN1GhQ/s16000/7u68gKPJwY8QjaC.png)

*The final step to complete the migration is to roll out spaces, making migrated spaces and their content available to users.*

### Additional details

- The Chat migration tool doesn’t delete or modify existing Google Chat spaces or messages.
- You can also run a delta migration, which will migrate any messages added to Teams channels since the primary migration. Messages that are already successfully migrated are skipped.
- Once a migration is complete, you can export a report that contains detailed information regarding content that skipped, failed or had warnings during the migration.
- You can find more information in our Help Center about [migrating other forms of data from different types of source accounts](https://support.google.com/a/answer/6003169).

### Getting started

- **Admins:** 
- To perform a migration, you must be a Workspace [super admin](https://support.google.com/a/answer/2405986) and a [Microsoft Teams Global Administrator](https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference#global-administrator).
- Visit the Help Center to learn more about [migrating chat messages](https://support.google.com/a/topic/15316138?hl=en&ref_topic=14012345&sjid=7864063744226430926-AP).

### Rollout pace

- This feature is available now.

### Availability

- Available for all Google Workspace customers
