# Configure your Google Groups settings for increased security

Source: https://workspaceupdates.googleblog.com/2018/06/configure-your-google-groups-settings.html

From creating team mailing lists to processing support tickets to hosting internal discussions, many organizations use Google Groups to connect and collaborate in the workplace. But as with any communication tool, it’s important that your settings deliver the right balance between sharing and security.


By default, Google Groups are set to private; there have been a small number of instances, however, where customers have accidentally shared sensitive information as a result of misconfigured Google Groups privacy settings. That’s why it’s important to understand how you can tailor the privacy configurations of Google Groups to align with your organization’s policies. Details of how to do this are part of our comprehensive [security best practices](https://support.google.com/a/answer/7587183) for G Suite, which we’ve discussed in previous [blog posts](https://www.blog.google/products/g-suite/8-swift-steps-g-suite-admins-can-take-secure-business-data/).


**Default protections against accidental misconfigurations**

To help prevent data from being accidentally shared, by default Google Groups’ sharing settings are set to best protect privacy:


- **Viewing groups:** By default, no one outside your domain can view or search groups in your domain.
- **Posting to groups:** By default, no one outside your domain can post to your groups.
- **Joining groups:** By default, no one outside your domain can become a group member.
- **Creating groups:** By default, only those within your domain can create groups.


G Suite admins can adjust each of these default settings individually. They can [review and update](https://support.google.com/a/answer/167097) the sharing permissions for their domains from the Admin console, while end users can [review and update](https://support.google.com/groups/answer/2464975) Google Groups permissions in group settings. Admins can also manage groups [using the Directory API](https://developers.google.com/admin-sdk/directory/v1/guides/manage-groups), and group settings can be managed [using the Groups Settings API](https://developers.google.com/admin-sdk/groups-settings/manage).


**Viewing groups: configuring settings at the domain level**

Admins can control who can view groups at the domain level, under “access to groups.” There are two options:


- *Private*, the default setting, means no one outside of your domain can access your groups, and your users and domain admins do not have the ability to create public groups.
- *Public on the Internet* means users can create public groups, and individuals outside your domain can access content discussed in these groups.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRS3B6uaRd8dDURisru5MDzJML4VcfsUHioSu51YJVNSWmV3DrsuXsnUSbAaNjrN33cHl4j0KtlBDETUhoLGk8BrGzW38vwP0no_wZjKXGQVzHZUkw2dsr_I52Qb2kMdB_JiKKSIGWvek/s640/Groups1.png)


You should carefully consider whether to change the access to groups from *Private* to *Public on the Internet*. If you give your users the ability to create public groups, you can always change the domain-level setting back to private. This will prevent anyone outside of your domain from accessing any of your groups, including any groups previously set to public by your users.


**Viewing groups: configuring the default view for new groups**

Even if you turn on the *ability* to create public groups, all new groups will be private by default and users will need to proactively change individual group settings to make them public. As an admin, you can change this default setting so that view access for new groups is limited to all members of your domain or a subset of group members.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiV3KIu8OWEqMKKE0eLRr1YpOcGPf5aM1OuHbO_IpsyNH8Xv2z4j6IH3EQnaBgOoj4Yvw2R1OwxZ6xTySKGhtmmSyJiiADp26YUVsTp_-80U3k8VW2_tpgEGz96z7wq_UnFdugVtN5YxlQ/s640/Groups2.png)


We recommend you choose the setting that makes the most sense based on how your organization uses Google Groups. Remember, this is the *default* setting for new groups—group owners can still change settings at the group level (although if admins set “access to groups” to private, users won’t be able to allow anyone on the internet to view the group).


**Posting to groups: configuring who can contact group members**

By default, external users cannot post to groups. In some instances, however, you may want external individuals to be able to contact a group—for example, when handling incoming sales or support requests. This can be done without making the ability to view topics in a group public.


As an admin, you can allow posts from outside your domain to specific groups within the settings for that individual group (by selecting “Public” under Post). This setting applies regardless of whether group topics are set to public or private.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg4y8J6RMiwO9IfwOHRs87GBW8eI5N_TpaouxefbfTbAsSv38gsR_FncGo0icjWqds9NzLMiSczlVIwqCDL9-JL-V_gLaUFJQf0q3TOeFU4yV_L9t2_4k9gr1KlTlOAzzBrlWFROGQwK1I/s640/Groups3.png)


As an admin, you can also give group owners the ability to authorize external posts via the Admin console setting under “Member & email access.”


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjprAtLzvCAztvn9ZmdzkTTlsxrMdE-RUVuvq0hAcNyowcz7XQtRyYNVSYpahFAg5rj8blx7ITiRA_v8yfpRhI0Nz7dnHnBPn4iD4J5xAhr_MisblQI2N-Gc8si6X0J6E22Hc8V_MUrqRg/s640/Groups4.png)


**Joining groups: configuring group membership**

By default, only users in the group’s domain can be group members. Admins, however, can [add external members](https://support.google.com/a/answer/167102) directly to groups, and they can also enable group owners to add external members—for example, if they need to communicate with a vendor organization. Admins can also to add external members regardless of the status of the setting.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhqkWHAD5mB9_4rHw-4uXOSUfSlME-t_fj74sbUZ40PCbbpjIxzoIkR9XJN15MClNa3phNPX5PwDcnYoNa3M8MPfx2_I43QI9KcLRcESYyxSQiXQGlGtRYNQuGouL6TXqixRmDAIGvz0h8/s640/Groups5.png)


**Creating groups: configuring who can create new groups**

As an admin, you can also decide who can create groups within your organization. By default, anyone in your domain can create groups.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgmzk1TPY03_4MNkVojBAkmdrOlgoWgrG_YIMfoeSazQQVRk3v7Lmct4EUW90oX7hqPN4Xxg8hIdKQPzmmdgPN1cpdHchC03vz765vIr03tndtW2SK2t5aYM7yAJeggb9NTYS8wBvhO3G8/s640/Groups6.png)


If you allow users in your domain create public Google Groups *and* give anyone in your domain the ability to create groups, you’re trusting your users to manage their settings and use these groups appropriately. It’s worth carefully considering whether this configuration makes the most sense for your organization.


For more information on securing your Google Groups, visit our [Help Center](https://support.google.com/a/answer/167093). You may also want to review our [security best practices across G Suite](https://support.google.com/a/answer/7587183).


**More Information**

[Help Center: Google Groups security](https://support.google.com/a/answer/167093)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
