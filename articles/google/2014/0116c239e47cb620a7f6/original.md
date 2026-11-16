# Installable triggers in add-ons for Google Docs and Sheets

Source: https://workspaceupdates.googleblog.com/2014/10/installable-triggers-in-add-ons-for.html

*Originally posted to the[Google Apps Developer blog](http://googleappsdeveloper.blogspot.com/)*

[Earlier this year](http://googleappsdeveloper.blogspot.com/2014/03/add-ons.html), we introduced

[add-ons for Google Docs and Sheets](http://developers.google.com/apps-script/add-ons)—packaged Apps Script projects that users can easily install from

[our add-on store](https://docs.google.com/spreadsheets/create?addon_store)to get extra functionality and features.

Since then, plenty of developers told us they were eager to add [installable Apps Script triggers](https://developers.google.com/apps-script/guides/triggers/installable) to their add-ons. We're happy to announce that now you can do just that, making it possible to respond to more user actions. For example, a spreadsheet add-on can now react when a user submits a response to a Google Form, or can call a method that requires authorization when a user edits a cell.

Add-ons can now programmatically create and manage these installable triggers:

- Sheets add-ons can use the change, edit, open, and form-submit installable triggers.
- Docs add-ons can use the (new!) open installable trigger.

To see the power of installable triggers in action, check out developer Romain Vialard's

[Yet Another Mail Merge](https://chrome.google.com/webstore/detail/yet-another-mail-merge/mgmgmhkohaenhokbdnlpcljckbhpbmef), which has already been updated. The original YAMM lets users quickly personalize Gmail drafts by replacing placeholder fields with data from a spreadsheet. The new version uses a trigger to send an email whenever a form is submitted.

If you've worked with installable triggers before, you'll find that they behave a little differently in add-ons (for one thing, there are no pesky "Summary of failures" emails!), so [be sure to check out the documentation](https://developers.google.com/apps-script/guides/triggers/installable#installable_triggers_in_add-ons).

Posted by Edward Jones, Googler


**Release track:**

Rapid release and Scheduled release



*Note: all launches are applicable to all Google Apps editions unless otherwise noted*

[**whatsnew.googleapps.com**](http://whatsnew.googleapps.com/)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://fusion.google.com/add?source=atgs&feedurl=http%3A//feeds.feedburner.com/GoogleAppsUpdates)
