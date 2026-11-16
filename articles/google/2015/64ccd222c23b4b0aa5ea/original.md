# New domain management features in the Admin SDK

Source: https://workspaceupdates.googleblog.com/2015/10/new-domain-management-features-in-admin.html

*Posted by Sushmit Goswami, Product Manager, Google Apps for Work, and Wesley Chun, Developer Advocate, Google Apps*


*(Cross-posted on the[Google Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2015/10/google-apps-new-domain-management.html))*

[Admin SDK](http://developers.google.com/admin-sdk?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog)now includes new domain management features. These new APIs let you programmatically manage domains for your Google Apps account, similar to other RESTful resources like

[Users](https://developers.google.com/admin-sdk/directory/v1/reference/users?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog),

[Groups](https://developers.google.com/admin-sdk/directory/v1/reference/groups?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog), etc., providing a superset of the domain management capabilities available on the

[Domains page](https://admin.google.com/AdminHome?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog#Domains:)in the Admin console today.

**Change your primary domain**

The

[Customers API](https://developers.google.com/admin-sdk/directory/v1/reference/customers?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog)gives enterprise developers and administrators the ability to swap the current primary domain with a selected secondary domain for a Google Apps installation. The “change primary” operation is essentially transparent to the user, but users moved to the secondary domain will be subject to certain restrictions (refer to this

[Help Center article](https://support.google.com/a/answer/182081)for details). Customers who want to rebrand their business with a new primary domain can follow this up by

[renaming users](http://support.google.com/a/answer/182084)from the old (now secondary) to the new (now primary) domain using the

[Users API](https://developers.google.com/admin-sdk/directory/v1/reference/users?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog).

**Add and remove domains and aliases**

The

[Domains API](https://developers.google.com/admin-sdk/directory/v1/reference/domains?utm_campaign=drive_update_gad_admin_sdk_100515&utm_source=appdev&utm_medium=blog)lets developers create tools for administrators to add and remove domains, similar to the functionality available on the Domains page in the Admin console. In addition, the API lets you programmatically add aliases for any domain, primary or secondary, but aliases for secondary domains can only be added via the API.

**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release

*Rollout pace:*

Full rollout (1–3 days for feature visibility)

*Impact:*

Admins only

*Action:*

Admin action suggested/FYI

**More Information**


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
