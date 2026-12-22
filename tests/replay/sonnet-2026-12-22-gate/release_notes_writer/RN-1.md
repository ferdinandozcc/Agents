# Release Notes: Version 2.4.0

## What's new in 2.4.0
This release makes it easier to work with your order data. You can now export orders to CSV. It also fixes a crash in the cart and patches a security issue in product comments. **It includes a breaking change:** the v1 orders API has been removed, so if you use it, please read the first section below.

## ⚠️ Breaking Changes
- **The v1 orders API (`/api/v1/orders`) has been removed.** Any integration still calling it will stop working. Switch to `/api/v2/orders` before upgrading.

## ✨ New Features
- **Export orders to CSV.** You can now download your orders as a spreadsheet-friendly file. This makes reporting, bookkeeping, and sharing data with your team much easier.

## 🐛 Bug Fixes
- **Fixed a crash when opening an empty cart.** The app now handles an empty cart normally, so you won't lose your place or have to restart.

## 🔒 Security
- **Patched a cross-site scripting (XSS) vulnerability in product comments.** This closes a gap that could have let malicious content run through comments, which keeps you and your customers safer.

---

Notes for the editor:
- **Left out on purpose:** the payment service refactor, the CI move to Node 20, and the lodash dependency bump. These are internal changes.
- **Please confirm:** if the lodash bump fixes a known vulnerability, it should move to the 🔒 Security section.
- **Please confirm:** the migration details for `/api/v2/orders`, such as differences in response format. I didn't have them, so you may want to link to a migration guide.
- **Please confirm:** the CSV export details, such as where the option appears in the app and any filters. I kept the entry general because the commit didn't say.
- **No Deprecated section:** none of the commits deprecate anything.