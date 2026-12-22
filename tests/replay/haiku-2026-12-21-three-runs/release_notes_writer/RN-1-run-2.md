# What's new in 2.4.0

Version 2.4.0 adds a way to export your orders to a spreadsheet-friendly CSV file, fixes a crash that could happen when your cart was empty, and closes a security hole in product comments. This release also removes the old v1 orders API, so if you connect other tools to your orders, you'll need to update them.

## ⚠️ Breaking Changes

- **The v1 orders API has been removed.** Requests to `/api/v1/orders` will no longer work. Switch to `/api/v2/orders` — Why it matters: any integration still calling the old address will stop receiving order data until it's updated.

## ✨ New Features

- **Export orders to CSV.** You can now download your orders as a CSV file — Why it matters: you can open them in Excel or Google Sheets for reporting, bookkeeping, or sharing with your team.

## 🐛 Bug Fixes

- **Fixed a crash on an empty cart.** The app no longer closes unexpectedly when you open your cart with nothing in it — Why it matters: you can browse and check out without interruptions.

## 🔒 Security

- **Fixed a cross-site scripting (XSS) vulnerability in product comments.** Malicious code that could be hidden in product comments can no longer run in your browser — Why it matters: it keeps your account and personal information safer when you read reviews.

## ⚡ Improvements

_No user-facing improvements in this release._

## 🗑️ Deprecated

_None in this release._

---

Notes for the editor:

- **Omitted as internal:** "extract payment service" (refactor) and "move pipeline to node 20" (CI).
- **Omitted dependency bump:** "bump lodash" was left out as a routine update. If this version of lodash fixes a known vulnerability, add it under 🔒 Security.
- **Please confirm before publishing:**
  - Whether v2 orders responses have the same fields as v1. If not, add a short migration note with the differences.
  - Whether a migration guide or deprecation notice was shared before the v1 removal, and whether it should be linked here.
  - The CSV export entry doesn't mention which order fields are included. Add that detail if you want to set expectations.