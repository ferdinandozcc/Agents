# What's new in 2.4.0

Version 2.4.0 makes it easier to take your order data with you. It also fixes a crash in the cart and closes a security gap in product comments. This release removes the old v1 orders API, so anyone who still uses it needs to switch to v2.

## ⚠️ Breaking Changes

- **The v1 orders API (`/api/v1/orders`) has been removed.** Any integration or script that still calls it will stop working. Switch to `/api/v2/orders` before upgrading.

## ✨ New Features

- **You can now export your orders to CSV.** Open your order data in a spreadsheet to report, reconcile, or share it without copying anything by hand.

## 🐛 Bug Fixes

- **Fixed a crash when opening an empty cart.** The app now handles an empty cart without closing unexpectedly.

## 🔒 Security

- **Patched a cross-site scripting (XSS) vulnerability in product comments.** Malicious content in a comment can no longer run in other users' browsers, which keeps your account and data safer. We recommend updating soon.

---

Notes for the editor
- I left out three commits as internal: the payment service refactor, the CI move to Node 20, and the lodash bump.
- Please confirm whether the lodash bump fixed a security issue. If it did, I'll add it under 🔒 Security.
- Please check whether the v1 removal was announced earlier as a deprecation. If so, I can add a link or a date.
- Please confirm where users can find the CSV export (for example, a button on the Orders page). I didn't want to guess. I can add a line on how to use it.