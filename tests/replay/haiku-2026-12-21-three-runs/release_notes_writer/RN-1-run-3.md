# Release Notes: Version 2.4.0

**What's new in 2.4.0:** You can now export your orders to a CSV file for spreadsheets and reports. We fixed a crash that could happen with an empty cart and patched a security issue in product comments. This release also includes a breaking change to the orders API, so please read the first section if you build integrations.

## ⚠️ Breaking Changes

- **The original orders API has been removed (`/api/v1/orders`).** Use `/api/v2/orders` instead. Any tools or integrations that still call the old address will stop working, so update them before upgrading.

## ✨ New Features

- **Export orders to CSV.** Download your order history as a CSV file that opens in Excel, Google Sheets, or other spreadsheet tools, making it easier to review sales and build reports.

## 🐛 Bug Fixes

- **Fixed a crash on an empty cart.** The app no longer closes unexpectedly when you open your cart with no items in it.

## 🔒 Security

- **Fixed a vulnerability in product comments.** Malicious code could previously be hidden in product comments and run in other users' browsers. Comments are now handled safely, which protects you and other shoppers.

---

Notes for the editor:
- **Left out (internal):** the payment service refactor, the CI pipeline move to Node 20, and the lodash dependency bump. None of these change user-facing behavior. The lodash bump was not described as security-related; if it fixed a known vulnerability, consider adding it under Security.
- **Please confirm:** the CSV export's exact contents and file format, and whether the security fix should be described with more or less detail (some teams prefer not to describe vulnerabilities in detail until users have upgraded).
- **Please confirm:** whether a migration guide for the v1 to v2 orders API should be linked from the Breaking Changes section.