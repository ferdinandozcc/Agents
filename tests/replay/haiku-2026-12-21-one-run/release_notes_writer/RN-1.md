# What's new in 2.4.0

Version 2.4.0 adds a way to export your orders to CSV, fixes a crash that could happen with an empty cart, and closes a security gap in product comments. It also retires the old version 1 orders API, so if your integration uses it, you'll need to switch to version 2.

## ⚠️ Breaking Changes

- **The version 1 orders API has been removed** — Requests to `/api/v1/orders` will no longer work. Switch to `/api/v2/orders` to keep your integration running. Switching now means your app won't lose access to order data when the old endpoint stops responding.

## ✨ New Features

- **Export your orders to CSV** — You can now download your orders as a spreadsheet file, so it's easier to review sales, reconcile payments, or share records with your accountant.

## 🐛 Bug Fixes

- **Fixed a crash on empty carts** — The app no longer closes unexpectedly when you open a cart that has no items, so browsing and checkout stay smooth.

## 🔒 Security

- **Closed a security gap in product comments** — Malicious code that someone could hide in a product comment can no longer run in other shoppers' browsers, which keeps your account and personal information safer.

## 🗑️ Deprecated

- No deprecations in this release.

---

Notes for the editor:

- **Skipped:** the internal payment service refactor, the CI pipeline move to Node 20, and the `lodash` dependency bump. None of these change user-facing behavior. If the `lodash` bump fixed a known vulnerability, add it under 🔒 Security.
- **Confirm the breaking change details:** the v1 removal is clear from the commit, but I don't know whether the v2 orders endpoint returns the same fields as v1. If the response format changed, add a short migration note with an example.
- **Confirm the CSV export scope:** I don't know where the export button lives or whether it exports all orders or only filtered ones. Add that detail if users need it to find the feature.
- **Security wording:** I kept the XSS description non-technical. If you want a CVE reference or a note about whether any user data was exposed, add it here.