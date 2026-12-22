# Release Notes: Version 2.4.0

## What's new in 2.4.0
This release makes it easier to work with your order data. You can now export orders to CSV. We've also fixed a crash in the cart and closed a security gap in product comments. **This update removes the v1 orders API, so please read the Breaking Changes section if you use it.**

## ⚠️ Breaking Changes
- **The v1 orders API (`/api/v1/orders`) has been removed.** Any integration still calling this endpoint will stop working. Switch to `/api/v2/orders` before you upgrade.

## ✨ New Features
- **Export orders to CSV.** You can now download your orders as a spreadsheet-friendly file. This makes reporting, bookkeeping, and sharing data with your team much easier.

## 🐛 Bug Fixes
- **Fixed a crash when opening an empty cart.** The app now handles an empty cart normally, so you can browse and shop without interruptions.

## 🔒 Security
- **Patched a cross-site scripting (XSS) vulnerability in product comments.** This stops malicious content in comments from running in other users' browsers, which keeps your account and data safe.

---

Notes for the editor
- **Left out on purpose:** the payment service refactor, the CI move to Node 20, and the lodash dependency bump. These are internal changes with no user-facing impact.
- **Please confirm:** if the lodash bump fixed a known vulnerability, it should be added under 🔒 Security.
- **Please confirm:** the commits don't say whether v1 was deprecated in an earlier release. If it wasn't, you may want to say how much notice users got. Also confirm whether the v2 response format differs from v1. If it does, add a short migration note or a link to the docs.
- **Please confirm:** the CSV export commit doesn't say where the feature lives in the UI, or whether it covers all orders or only filtered ones. Add that detail if you have it.
- There were no deprecations in these commits, so I left out that section.