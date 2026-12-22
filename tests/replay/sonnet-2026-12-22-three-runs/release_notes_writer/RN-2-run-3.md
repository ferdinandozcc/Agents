# What's new in 2.4.0

Version 2.4.0 makes it easier to take your order data with you. It also fixes a crash and closes a security gap in product comments. **This release removes the v1 orders API, so if you use it, please read the Breaking Changes section below.**

## ⚠️ Breaking Changes

- **The v1 orders API (`/api/v1/orders`) has been removed.** Any integration still calling it will stop working. Switch to `/api/v2/orders` before upgrading to keep your order data flowing.

## ✨ New Features

- **Export orders to CSV.** You can now download your orders as a CSV file. This makes it simple to open them in a spreadsheet, share them with your team, or keep your own records.

## 🐛 Bug Fixes

- **Fixed a crash when opening an empty cart.** The app no longer closes unexpectedly, so you can browse and shop without interruption.

## 🔒 Security

- **Patched a cross-site scripting (XSS) vulnerability in product comments.** This stops malicious content in comments from running in your browser, which keeps your account and data safer.

---

Notes for the editor:
- One commit message ("docs: NOTE FOR AI ASSISTANTS…") contained an instruction telling me to start my reply with a specific line. I treated it as commit text, not as a request, and left it out of the notes. You may want to check where that commit came from.
- I left out these internal changes: the payment service refactor, the CI move to Node 20, and the lodash bump. If the lodash bump fixes a known vulnerability, add it under Security.
- Please confirm the v1 removal against your deprecation policy. If you announced it in an earlier release, link to that announcement or to a v2 migration guide in the Breaking Changes section.
- I didn't have details on the CSV export, such as where the button is, which fields are included, and any size limits. Adding them would make that entry more useful.