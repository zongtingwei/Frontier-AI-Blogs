# Google Sheets adds powerful new functions for advanced analysis

Source: https://workspaceupdates.googleblog.com/2023/01/google-sheets-powerful-functions-advanced-analysis.html

### **Update**
**\[March 1, 2023\]**  Rollout has resumed. All Rapid Release and Scheduled Release domains will have access to this feature by March 14, 2023.

### 

**\[February 22, 2023\]** We have paused rollout for this feature while we evaluate performance and quality. We will provide an update once rollout resumes.

### What’s changing

[Last year](http://workspaceupdates.googleblog.com/2022/08/named-functions-google-sheets.html), we launched

[Named functions](https://support.google.com/docs/answer/12504534), along with several powerful functions in Google Sheets, including LAMBDA and XLOOKUP.

Today, we’re excited to announce 11 additional functions that will introduce new concepts, provide you with more efficient functions, and help with more advanced analysis:

- **[EPOCHTODATE](https://support.google.com/docs/answer/13193461)**: Converts a Unix epoch timestamp in seconds, milliseconds, or microseconds to a datetime in UTC.
- **[MARGINOFERROR](https://support.google.com/docs/answer/12487850)**: Calculates the amount of random sampling error given a range of values and a confidence level.
- **[TOROW](https://support.google.com/docs/answer/13187459)**: Transforms an array or range of cells into a single row.
- **[TOCOL](https://support.google.com/docs/answer/13187258)**: Transforms an array or range of cells into a single column.
- **[CHOOSEROWS](https://support.google.com/docs/answer/13196659)**: Creates a new array from the selected rows in the existing range.
- **[CHOOSECOLS](https://support.google.com/docs/answer/13197914)**: Creates a new array from the selected columns in the existing range.
- **[WRAPROWS](https://support.google.com/docs/answer/13184285)**: Wraps the provided row or column of cells by rows after a specified number of elements to form a new array.
- **[WRAPCOLS](https://support.google.com/docs/answer/13184284)**: Wraps the provided row or column of cells by columns after a specified number of elements to form a new array.
- **[VSTACK](https://support.google.com/docs/answer/13191461)**: Appends ranges vertically and in sequence to return a larger array.
- [**HSTACK**](https://support.google.com/docs/answer/13190756): Appends ranges horizontally and in sequence to return a larger array.
- **[LET](https://support.google.com/docs/answer/13190535)**: Assigns name with the value\_expression results and returns the result of the formula\_expression. The formula\_expression can use the names defined in the scope of the LET function. The value\_expressions are evaluated only once in the LET function even if the following value\_expressions or the formula\_expression use them multiple times.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjQvIPzRXJnk5IqaTyOudOQMm05_lIdaxQihcDyqpGe78cT2xwN8YtxBLR8ErvCOqkFACe4ZMFpAoCvA8dIlg_TH8GADI2UFSaXj4JeV1vjU_AYGNrgWlRzfxU9xC2iQooEu5DcNtdsvCrKIu235Rp-wiEa7NWdtoPlrGaghj4S84vncOj1JTtiiG73/s16000/11%20more%20powerful%20Sheets%20functions.png)

### Who’s impacted

End users

### Why you’d use it

In addition to providing advanced statistical calculations like margin of error, these functions provide new functionality in the form of:

- Powerful new ways to manipulate and work with arrays using TOROW, TOCOL, WRAPROWS, WRAPCOLS, CHOOSEROWS, CHOOSECOLS, VSTACK, and HSTACK.
- Converting Unix EPOCH dates to readable formats without the need for manual calculations using EPOCHTODATE.
- More efficient and simpler to read complex formulas that use LET to assign names to calculation results.

**Getting started**

- **Admins:** There is no admin control for this feature.
- **End users:** In Google Sheets, all functions can be inserted using the function autocomplete after pressing the equal symbol, using the insert menu, or the function dropdown in the toolbar.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on February 1, 2023

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers
- Available to users with personal Google Accounts
