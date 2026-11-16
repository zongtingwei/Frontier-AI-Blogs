# Extract and categorize data in AppSheet with the power of Gemini

Source: https://workspaceupdates.googleblog.com/2025/05/extract-and-categorize-data-in-appsheet-with-gemini.html

### What’s changing

At [Google Cloud Next 2025](https://youtu.be/R0KeMD2bP6M), we introduced **Gemini in AppSheet solutions for AppSheet Enterprise Plus users**. Now you can automatically extract key information from uploaded photos, parse through complex PDFs, or even categorize, route and prioritize incoming requests based on their content – all seamlessly within your existing AppSheet apps. The new **AI Task (Preview) feature**, powered by Gemini, makes this a reality.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgBlC9GNnclJFcjVB8SY5VDn_qfFo9Aj3EyQGZGKw88bJnwGK9EjWJe6LFqc5-JIeF3BBFcf2ZhdBx3UWrEShou8kjGTbiXv0_IL4C8sMASERAb_N47kVZRLzzINSfzm5OLKQQxArl6Po3UXXZoFZUQktu9KclHTdcjWy_-lr0uzO4YjrTF4yFGyanQSBo/s16000/9HZicVtAgG4ciVg.png)

AppSheet Enterprise Plus users can now leverage this new 'AI Task' when building automations. These AI tasks make Gemini handle the heavy lifting, allowing it to supercharge your processes. Whether it's [extracting](https://support.google.com/appsheet/answer/15969430) details from equipment photos, [processing](https://support.google.com/appsheet/answer/15969430) PDF purchase orders, or [categorizing](https://support.google.com/appsheet/answer/15983005) incoming requests by their nature, Gemini is here to assist—all directly within your AppSheet.

To ensure these AI-powered features work precisely as you intend, you can quickly test individual steps within your workflow using the [integrated AI Task Step Testing feature](https://support.google.com/appsheet/answer/15960410), now generally available (GA). This allows you to iterate with speed and confidence.

The AI Task, [extract](https://support.google.com/appsheet/answer/15969430), and [categorize](https://support.google.com/appsheet/answer/15983005) functionality is available for all AppSheet Enterprise Plus users [in preview](https://support.google.com/appsheet/answer/13270531). [AI Task Step](https://support.google.com/appsheet/answer/15960410) testing is now GA for all AppSheet Enterprise Plus users.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhg8fN6EGVhDcCmIfr-7X3qHJE7vp4oBWFqjQTv6LR-tao4__d7A0V5zsl3gqHLkMYBpuzHgvBQy_rNgfGFlA5h9dFebefHK8RJRTk47Me6zusHFwm5_O5dSSn35fLKdSwnmBvBpDVKsTvaObOlRWxyG81JQ4LUOo79AT2ZaS3n6D9LyAy8_caYnm0IPdY/s16000/4Ybt8cav7bCCMKS.png)

*Testing the extract AI Task feature in AppSheet*

### Who’s impacted

### Why it’s important

- Get started quickly: The extract and categorize AI capabilities work out-of-the-box once enabled (see "Getting started" below).
- Customize with context: Easily add additional context or instructions to tailor the results to your specific needs.

**Extract Information:**

- Have technicians snap a photo of equipment; use the AI Task to automatically extract the Serial Number, Model Number, or Meter Reading into your AppSheet table.
- Process uploaded purchase orders (PDFs) or photos of shipping labels to extract PO numbers, company names, tracking numbers, or addresses.
- Extract key details like location, date, or names from incident reports.
- Extract purchase details from a PDF contract, categorize order details by fulfillment team, and assign follow up action items.

**Categorize Records:**

- Analyze the description in employee expense submissions and automatically categorize them by type ("Travel", "Meals", "Software", "Training").
- Read incoming facility maintenance requests and categorize them by urgency ("High", "Medium", "Low") or equipment type ("HVAC", "Plumbing", "Electrical").
- Classify customer survey responses or feedback form submissions into types like "Bug Report", "Feature Request", "Positive Feedback", or "Billing Inquiry".

### Additional details

- **Usage of AI tasks during preview:** During this Public Preview phase, AppSheet Enterprise Plus users have complimentary access to explore and learn these Gemini AI Task capabilities. We plan to track usage against entitled credits when these AI Task features become generally available.
- **Testing quotas:** Running inline tests using the AI Task Step Testing feature will count towards your [general AppSheet automation limits](https://support.google.com/appsheet/answer/11828262) and entitled credits when AI Task becomes generally available.
- Admin governance policies can be applied as described below in "Getting started."
- App creators must enable preview features for their apps as described below in "Getting started."

### 

Getting started

- **Admins:** 
- **Optional:** For AppSheet Enterprise Plus accounts, Gemini features are accessible to app creators who follow the steps below. However, Admins can define governance policies to control or disable the use of AI Tasks powered by Gemini. Learn more about [controlling which app creators can use AI in automations](https://support.google.com/appsheet/answer/16052764).
- **End users:**
-  **App Creators - Required for Preview access:** 
- To use Gemini in AppSheet solutions’ AI Tasks during this public preview, please follow the instructions to [turn Gemini in AppSheet solutions on or off](https://support.google.com/appsheet/answer/16106849).
As part of this process, you will need to ensure your app is included in the AppSheet preview program -[learn more about the AppSheet preview program here](https://support.google.com/appsheet/answer/13270531?sjid=12734218282636499463-NC). **This step is required for access <u>unless</u> an organization or team policy prevents usage (see the Admin section above).**
- As you explore the new Gemini AI Task capabilities in AppSheet, your feedback is invaluable in helping us shape this feature for GA. We encourage you to take a few minutes to [share your thoughts through our feedback survey](https://google.qualtrics.com/jfe/form/SV_4YGTx5op6nzRdHw). Your responses are confidential and will be used for research purposes only.

### Rollout pace

- Gemini in AppSheet solutions’ Extract and Categorize AI tasks are now available in preview.
- AI Task Step Testing is GA for all AppSheet Enterprise Customers.

### Availability

- Gemini in AppSheet solutions (preview) and AI Task Step Testing require an AppSheet Enterprise Plus account

### Resources

- [AppSheet Help: Turn Gemini in AppSheet solutions on or off](https://support.google.com/appsheet/answer/14780607)
- [AppSheet Help: Control which app creators can use AI in automations (Admin governance)](https://support.google.com/appsheet/answer/16052764)
- [AppSheet Help: Turn on the AppSheet preview program](https://support.google.com/appsheet/answer/13270531)
- [AppSheet Help: Extract information using AI](https://support.google.com/appsheet/answer/15969430)
- [AppSheet Help: Categorize information using AI](https://support.google.com/appsheet/answer/15983005)
- [AppSheet Help: Use AI in automations](https://support.google.com/appsheet/topic/16043317?hl=en&ref_topic=11433886&sjid=12734218282636499463-NC)
