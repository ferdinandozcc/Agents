# What's new in 2.4.0

Version 2.4.0 adds a way to export your orders to CSV, fixes a crash when your cart is empty, and closes a security gap in product comments. This release also removes the old v1 orders API, so if your integration uses it, you'll need to switch to v2 before upgrading.

## ⚠️ Breaking Changes

- **The v1 orders API has been removed** — If your tools or integrations call `/api/v1/orders`, they will stop working. Switch to `/api/v2/orders` to keep your order data flowing.

## ✨ New Features

- **Export orders to CSV** — You can now download your orders as a CSV file, so you can analyze them in a spreadsheet or share them with others.

## 🐛 Bug Fixes

- **Empty cart no longer crashes the app** — You can now view and use an empty cart without the app closing unexpectedly.

## 🔒 Security

- **Safer product comments** — We fixed a vulnerability that could allow malicious code to run when product comments were displayed. Comments are now handled more securely.

## 🗑️ Deprecated

- Nothing in this release.

---

Notes for the editor:

- **Omitted:** the refactor (extracting the payment service), the CI change (moving the pipeline to Node 20), and the lodash dependency bump. None of them change user-facing behavior. The lodash bump is only listed as a routine update, so I left it out. If it fixed a known vulnerability, add it under Security.
- **Please confirm the v1 → v2 migration:** I only know the endpoint paths changed. If the v2 response format, parameters, or authentication differ from v1, add a short migration note with the specifics. Users upgrading will need that.
- **Please confirm the XSS wording:** I described the fix in general terms. If you want to name the affected area or say whether users need to take any action, such as clearing a cache, tell me.
- **Date:** I didn't include a release date. Add one if your format calls for it.