# Adding more flexibility to functions in Sheets

Source: https://workspaceupdates.googleblog.com/2022/08/named-functions-google-sheets.html

### What’s changing

We’re introducing named functions, a new feature that allows you to create high-performance custom functions that support built-in Sheets formula constructs. To maintain reusability across files, you can also import named functions from existing Sheets files, allowing you to use functions created in one Sheets file in a different Sheets file.

![named functions](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjixNiSh5FC6giUEvbHtLkKMm8OJTN1_73R2h_ElZwJRQ0AvdFd29dasODMLzXL6Qbm84G-cRTmVURRzG2CGdqAsDLtaq55MXjy85Kh1275FLpS2r5g-9XrVPiF_LX8JoEoQyzvzGcZ93FZs8R-4NMAjQWfd6Oz68CB-ED6dwAvddQY_6yqJ7h-pPlu/s16000/Named%20functions.gif)

### Who’s impacted

Admins and end users

### Why it matters

Named functions provide greater formula flexibility, readability, and reusability within and across Sheets. Formulas that were previously complex and difficult to understand can now be simplified into more comprehensible and reusable named functions.

This feature also builds upon our recent formula enhancements: [intelligent corrections for formulas](http://workspaceupdates.googleblog.com/2022/04/intelligent-corrections-for-formulas-in.html) and [suggestions for formulas and functions](http://workspaceupdates.googleblog.com/2021/08/intelligent-formula-and-function-suggestions-in-google-sheets.html) in Sheets.

### Additional details

We’re also launching a bundle of new and powerful functions in Sheets:

- **LAMBDA:** Creates and returns a custom function, given a set of names and a formula\_expression which uses them. The formula\_expression can be calculated by calling the returned function with as many values as the names declared.
- **Lambda Helper Functions - MAP, REDUCE, BYROW, BYCOL, SCAN, MAKEARRAY:** Advanced array-operating functions which accept a reusable lambda as an argument along with an input array(s).
- **XLOOKUP:** Returns the values in the result range based on the position where a match was found in the lookup range. If no match is found, it returns the closest match.
- **XMATCH:** Returns the relative position of an item in an array or range that matches a specified value. XMATCH supports enhanced match and search functionality and allows wildcard matches with a question mark (?) or asterisk (\*).

### Getting started

- **Admins**: There is no admin control for this feature.
- **End users:**
- In Sheets, navigate to *Data > Named functions > Add new function > enter details > Next > Create.* You can then enter your custom formula into a Sheets’ cell.
- Named functions created in a Sheets file are available only in that file. To use named functions in another Sheet, select that file via Data > Named functions > import function > pick the named functions you want to add.
- Visit the Help Center to learn more about [Named functions](https://support.google.com/docs/answer/12504534).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility), with expected completion by September 26, 2022

### Availability

- Available to all Google Workspace customers, as well as legacy G Suite Basic and Business customers
- Available to users with personal Google Accounts
