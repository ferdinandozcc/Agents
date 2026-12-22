I've saved the PRD to `PRD_Mobile_Guest_Checkout.md`. You gave me enough to draft it without a full interview, so anything you didn't specify is marked TBD and listed under Open Questions. The author and timeline are also TBD.

---

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers who want to buy without committing to an account leave before completing payment. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider.

### Success Metrics
- Checkout conversion increases from 2.1% to 2.6% (mobile).

Measurement details (baseline window, measurement period, how conversion is defined, and whether the target applies to all mobile traffic or only first-time shoppers) are TBD. See Open Questions.

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has not purchased from us before.
- Wants to complete a purchase quickly and does not want to create an account to do so.
- Abandons checkout when an account is required.

## 4. User Stories

- As a first-time mobile shopper, I want to check out as a guest so that I can pay without creating an account.
- As a first-time mobile shopper, I want to enter my shipping and payment details in a single guest flow so that I can finish my order quickly.
- As a first-time mobile shopper, I want to be offered the option to create an account after my purchase (if we choose to offer it) so that I can track my order later without having to do it up front. *(Post-purchase account creation is a proposed option; confirm in Open Questions.)*
- As a product owner, I want guest checkout conversion measured on mobile so that we can tell whether the change meets the success metric.

## 5. Functional Requirements

1. Checkout on mobile must offer a guest checkout path that does not require account creation or login.
2. Guest checkout must collect the information needed to fulfill and charge the order (contact details, shipping address, payment details). Exact field list is TBD.
3. Payment must be processed by our current payment provider. No new payment provider is in scope.
4. Guest orders must be created and fulfilled the same way as account orders, except where noted in Open Questions.
5. Guest checkout must be available to first-time mobile shoppers. Whether it is available to all mobile shoppers or only first-time shoppers is TBD.
6. Order confirmation must be shown to the guest on completion. Order confirmation delivery channel (email, SMS, on-screen only) is TBD.
7. Analytics must track checkout starts, guest checkout selections, completed purchases, and abandonment at each checkout step, segmented by mobile and guest vs. account.

## 6. Non-Functional Requirements

- **Payments & compliance**: Card data handling must follow the current payment provider's setup and our existing compliance obligations. No change to where card data is stored or processed is permitted. Specific requirements are TBD.
- **Performance**: Latency targets for checkout steps are TBD.
- **Accessibility**: The guest checkout flow must meet our existing mobile accessibility standard. The standard itself is TBD.
- **Reliability**: Availability targets are TBD.
- **Privacy**: Guest personal data handling and retention rules are TBD.

## 7. Out of Scope

- Gift cards (in any checkout flow, guest or account).
- Changing or replacing the payment provider.
- Changes to account creation or login flows for returning customers, except as needed to coexist with guest checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest transactions with the existing integration. Confirmation of support is TBD.
- Analytics instrumentation to measure conversion by mobile and guest vs. account.

**Risks**
- Guest orders may make it harder to link repeat purchases to a customer. Mitigation: TBD.
- Without an account, customers may have fewer ways to get order support. Mitigation: TBD.
- Fraud exposure may increase for guest transactions. Mitigation (provider fraud tools, review rules): TBD.
- The success metric may not be reached. Baseline and target validity are TBD.

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. **Metric definition**: How is checkout conversion defined (sessions, carts, or users)? What is the baseline measurement window for 2.1%, and over what period is 2.6% to be reached?
2. **Scope of the metric**: Does the 2.6% target apply to all mobile checkouts or only first-time mobile shoppers?
3. **Eligibility**: Should guest checkout be available to all mobile shoppers or only first-time shoppers?
4. **Post-purchase account creation**: Will we offer account creation after a guest purchase? If so, how is it presented?
5. **Payment provider**: Does the current provider support guest transactions under our existing setup? Any contract or configuration changes needed?
6. **Guest data**: What fields are required? How is guest personal data stored, retained, and deleted?
7. **Fraud controls**: What fraud checks apply to guest orders?
8. **Order support**: How will guests look up orders and contact support?
9. **Order confirmation**: Which channel is used for confirmations and order updates?
10. **Accessibility and performance standards**: Which existing standards apply?
11. **Timeline, owners, and rollout**: Who owns design, engineering, and analytics? What is the rollout plan (e.g., phased or A/B test)?
12. **Gift cards**: Confirm gift card handling is excluded from this release, including any gift card balance used as a payment method in guest checkout.

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers who want to buy without committing to an account leave before completing payment. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider.

### Success Metrics
- Checkout conversion increases from 2.1% to 2.6% (mobile).

Measurement details (baseline window, measurement period, how conversion is defined, and whether the target applies to all mobile traffic or only first-time shoppers) are TBD. See Open Questions.

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has not purchased from us before.
- Wants to complete a purchase quickly and does not want to create an account to do so.
- Abandons checkout when an account is required.

## 4. User Stories

- As a first-time mobile shopper, I want to check out as a guest so that I can pay without creating an account.
- As a first-time mobile shopper, I want to enter my shipping and payment details in a single guest flow so that I can finish my order quickly.
- As a first-time mobile shopper, I want to be offered the option to create an account after my purchase (if we choose to offer it) so that I can track my order later without having to do it up front. *(Post-purchase account creation is a proposed option; confirm in Open Questions.)*
- As a product owner, I want guest checkout conversion measured on mobile so that we can tell whether the change meets the success metric.

## 5. Functional Requirements

1. Checkout on mobile must offer a guest checkout path that does not require account creation or login.
2. Guest checkout must collect the information needed to fulfill and charge the order (contact details, shipping address, payment details). Exact field list is TBD.
3. Payment must be processed by our current payment provider. No new payment provider is in scope.
4. Guest orders must be created and fulfilled the same way as account orders, except where noted in Open Questions.
5. Guest checkout must be available to first-time mobile shoppers. Whether it is available to all mobile shoppers or only first-time shoppers is TBD.
6. Order confirmation must be shown to the guest on completion. Order confirmation delivery channel (email, SMS, on-screen only) is TBD.
7. Analytics must track checkout starts, guest checkout selections, completed purchases, and abandonment at each checkout step, segmented by mobile and guest vs. account.

## 6. Non-Functional Requirements

- **Payments & compliance**: Card data handling must follow the current payment provider's setup and our existing compliance obligations. No change to where card data is stored or processed is permitted. Specific requirements are TBD.
- **Performance**: Latency targets for checkout steps are TBD.
- **Accessibility**: The guest checkout flow must meet our existing mobile accessibility standard. The standard itself is TBD.
- **Reliability**: Availability targets are TBD.
- **Privacy**: Guest personal data handling and retention rules are TBD.

## 7. Out of Scope

- Gift cards (in any checkout flow, guest or account).
- Changing or replacing the payment provider.
- Changes to account creation or login flows for returning customers, except as needed to coexist with guest checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest transactions with the existing integration. Confirmation of support is TBD.
- Analytics instrumentation to measure conversion by mobile and guest vs. account.

**Risks**
- Guest orders may make it harder to link repeat purchases to a customer. Mitigation: TBD.
- Without an account, customers may have fewer ways to get order support. Mitigation: TBD.
- Fraud exposure may increase for guest transactions. Mitigation (provider fraud tools, review rules): TBD.
- The success metric may not be reached. Baseline and target validity are TBD.

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. **Metric definition**: How is checkout conversion defined (sessions, carts, or users)? What is the baseline measurement window for 2.1%, and over what period is 2.6% to be reached?
2. **Scope of the metric**: Does the 2.6% target apply to all mobile checkouts or only first-time mobile shoppers?
3. **Eligibility**: Should guest checkout be available to all mobile shoppers or only first-time shoppers?
4. **Post-purchase account creation**: Will we offer account creation after a guest purchase? If so, how is it presented?
5. **Payment provider**: Does the current provider support guest transactions under our existing setup? Any contract or configuration changes needed?
6. **Guest data**: What fields are required? How is guest personal data stored, retained, and deleted?
7. **Fraud controls**: What fraud checks apply to guest orders?
8. **Order support**: How will guests look up orders and contact support?
9. **Order confirmation**: Which channel is used for confirmations and order updates?
10. **Accessibility and performance standards**: Which existing standards apply?
11. **Timeline, owners, and rollout**: Who owns design, engineering, and analytics? What is the rollout plan (e.g., phased or A/B test)?
12. **Gift cards**: Confirm gift card handling is excluded from this release, including any gift card balance used as a payment method in guest checkout.
