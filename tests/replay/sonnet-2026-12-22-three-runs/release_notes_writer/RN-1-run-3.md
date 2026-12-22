# What's new in 2.4.0

Version 2.4.0 lets you export your orders to a spreadsheet. It also fixes a crash in the cart and closes a security gap in product comments. This release removes the older v1 orders API, so if you use it, please read the Breaking Changes section below.

## ⚠️ Breaking Changes

- **The v1 orders API (`/api/v1/orders`) has been removed.** Any integration still calling this endpoint will stop working. Switch to `/api/v2/orders` before upgrading to keep your order data flowing.

## ✨ New Features

- **Export orders to CSV.** You can now download your orders as a CSV file. This makes it easy to open them in a spreadsheet, build reports, or share them with your team.

## 🐛 Bug Fixes

- **Fixed a crash when opening an empty cart.** The app no longer closes unexpectedly, so you can browse and add items without interruption.

## 🔒 Security

- **Patched a cross-site scripting (XSS) vulnerability in product comments.** Malicious content in a comment can no longer run in other users' browsers. This keeps your account and data safer.

---

Notes for the editor:
- **Left out on purpose:** the payment service refactor, the CI move to Node 20, and the lodash bump. These are internal changes with no direct user impact.
- **Please confirm:** if the lodash bump fixed a known vulnerability, it should be listed under Security.
- **Please confirm:** the commits don't say where the CSV export lives in the UI or whether it's also available via the API. Adding that would make the entry more useful.
- **Please confirm:** the commits don't give a v1 removal date or say whether it was deprecated earlier. If there was an earlier deprecation notice, consider mentioning it.
- **Please confirm:** the XSS fix may warrant a CVE or advisory link if one exists.