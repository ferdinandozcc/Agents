# Release Notes: Version 2.4.0

## What's new in 2.4.0
You can now export your orders to a spreadsheet-friendly CSV file. We also fixed a crash that happened with empty carts and closed a security gap in product comments. This release removes the older v1 orders API, so anyone still using it needs to switch to v2.

---

## ⚠️ Breaking Changes
**The v1 orders API (`/api/v1/orders`) has been removed.** Any integration still calling this endpoint will stop working. Switch to `/api/v2/orders` before upgrading to keep your orders flowing.

## ✨ New Features
- **Export orders to CSV.** You can now download your orders as a CSV file. This makes it easy to analyze them in a spreadsheet, share them with your team, or keep your own records.

## 🐛 Bug Fixes
- **Fixed a crash when opening an empty cart.** The app no longer closes unexpectedly, so you can browse and shop without interruption.

## 🔒 Security
- **Patched a cross-site scripting (XSS) vulnerability in product comments.** This closes a gap where malicious content in a comment could have run in someone's browser. Product pages and comment sections are now safer for everyone.

---

**Notes for the editor**
- I left out three commits as internal-only: the payment service refactor, the CI move to Node 20, and the lodash dependency bump.
- Please confirm the lodash bump wasn't a security fix. If it was, I'll add it under 🔒 Security.
- Please confirm whether the v1 API removal was announced or deprecated earlier. If it was, I can link to the migration guide or add a deprecation note.
- The commits don't say where the CSV export lives in the UI, such as a button on the Orders page. Adding that would help users find it.
- The commits don't say how serious the XSS issue was. If there's a CVE or advisory, consider referencing it.