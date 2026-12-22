I saved the PRD to `prd-guest-checkout-mobile.md`. You gave me enough to draft it, so I didn't run the full interview. Items I couldn't source from you are marked TBD and listed in Open Questions.

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers who want to buy without registering are stopped at this step and leave without completing the purchase.

**Who is affected:** First-time mobile shoppers.

**Current behavior:** Checkout requires an account, so shoppers who do not want to create one drop out.

**Impact:** Checkout conversion on mobile is currently 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep all payment processing with our current payment provider.

### Success Metrics

| Metric | Baseline | Target | Notes |
|---|---|---|---|
| Mobile checkout conversion | 2.1% | 2.6% | Primary success metric. Measurement window and exact definition of "checkout conversion" TBD. |

## 3. User Personas

**First-time mobile shopper (primary)**
- Shops on a mobile device.
- Has not purchased from us before.
- Is willing to buy but does not want to create an account to do so.
- Context, goals, and pain points beyond the above: TBD.

## 4. User Stories

1. As a first-time mobile shopper, I want to check out as a guest so that I can complete my purchase without creating an account.
2. As a first-time mobile shopper, I want to enter my payment and delivery details during guest checkout so that my order is placed and fulfilled.
3. As a first-time mobile shopper, I want to be offered the option to create an account (optional, not required) so that I can save my details for future orders. *(Whether this is offered, and when, is TBD.)*
4. As a returning customer with an account, I want checkout to work as it does today so that my experience is not disrupted.
5. As a product team member, I want to measure mobile checkout conversion for guest and account checkouts so that we can confirm the impact on the success metric.

## 5. Functional Requirements

**Guest checkout entry point**
- FR-1: On mobile, checkout must offer a path to purchase without creating an account.
- FR-2: The account-creation requirement must be removed from the guest path. Exact placement of the guest option (e.g., on the sign-in step) is TBD.

**Guest information capture**
- FR-3: Guest checkout must collect the information required to place and fulfil an order. The specific fields are TBD.
- FR-4: Guest checkout must collect an email address (or other contact method) for order confirmation and updates. Whether this is the sole contact field is TBD.

**Payments**
- FR-5: All payment capture must go through the current payment provider. No new payment provider or payment method is introduced by this work.
- FR-6: Guest orders must be processed through the same payment flow and provider integration as existing orders. Any provider configuration changes required for guest transactions are TBD.

**Order handling**
- FR-7: Guest orders must generate an order confirmation sent to the guest's contact address.
- FR-8: Guest orders must be retrievable by the guest for order status. The mechanism (e.g., order lookup via email and order number) is TBD.

**Account conversion (optional)**
- FR-9: Post-purchase, the guest may be offered the option to create an account using their order details. Whether this is in scope for v1 is TBD.

**Analytics**
- FR-10: Checkout events must be tagged so that guest and account checkouts can be compared on mobile conversion.

**Existing behavior**
- FR-11: Checkout for account holders and desktop users must not change as part of this work. (Confirm whether desktop is in scope: TBD.)

## 6. Non-Functional Requirements

- **Security & compliance:** Guest checkout must meet the same security and compliance requirements as account checkout, including handling of personal data. Specific requirements and any privacy notice changes are TBD.
- **Performance:** Latency targets for the guest checkout flow are TBD.
- **Reliability:** Availability and error-handling targets are TBD.
- **Accessibility:** The guest checkout flow must meet the same accessibility standard as the rest of the mobile experience. Target standard TBD.
- **Localization:** Supported locales and currencies for guest checkout are TBD.
- **Observability:** Guest checkout funnel steps and drop-off points must be instrumented.

## 7. Out of Scope

- **Gift cards** (explicitly excluded from this work).
- Changing or replacing the current payment provider.
- Changing account-based checkout behavior for existing customers, except as required to present the guest option.

Other exclusions (e.g., desktop, app vs. mobile web, guest-to-account merging of past orders) are TBD and should be confirmed.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest (non-account) transactions for our setup. Confirmation required.
- Order management and fulfilment systems: must accept orders without an associated account. Confirmation required.
- Analytics/instrumentation: needed to measure the success metric.
- Design: guest checkout flow designs. Owner TBD.
- Legal/privacy: review of guest data collection. Owner TBD.

**Risks**
- **Fraud exposure:** Guest checkout can increase fraud and chargeback risk without account history. Mitigation TBD.
- **Lower repeat purchase:** Guests without accounts may be harder to retarget or retain. Mitigation (e.g., optional account creation post-purchase) TBD.
- **Metric attribution:** Conversion change may be confounded by other releases during the measurement period. Mitigation TBD.
- **Provider limitations:** If the payment provider restricts guest transactions, the design may need to change.

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. What is the exact definition of "checkout conversion," and over what measurement window will the 2.1% to 2.6% target be evaluated?
2. Does the current payment provider support guest transactions in our setup, and does it require any configuration changes?
3. Is the guest option offered on the existing sign-in step, or as a separate entry point?
4. Which fields are required for guest checkout? Is email the only contact field?
5. Is post-purchase account creation offered in v1, or deferred?
6. How do guests check order status? Is order lookup required in v1?
7. Is desktop in scope, or mobile only?
8. Is the mobile experience native app, mobile web, or both?
9. What are the performance, reliability, and accessibility targets?
10. What are the privacy, data retention, and compliance requirements for guest data? Does the privacy notice need updating?
11. What is the fraud-prevention approach for guest orders, and what is the acceptable risk level?
12. Are there existing guest-to-account data merge needs for shoppers who later create an account?
13. What is the timeline, and who are the named owners (PM, design, engineering, legal)?
14. Who is the author of this PRD?
15. Are there other releases or experiments running during the measurement period that could affect conversion?

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers who want to buy without registering are stopped at this step and leave without completing the purchase.

**Who is affected:** First-time mobile shoppers.

**Current behavior:** Checkout requires an account, so shoppers who do not want to create one drop out.

**Impact:** Checkout conversion on mobile is currently 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep all payment processing with our current payment provider.

### Success Metrics
| Metric | Baseline | Target | Notes |
|---|---|---|---|
| Mobile checkout conversion | 2.1% | 2.6% | Primary success metric. Measurement window and exact definition of "checkout conversion" TBD. |

## 3. User Personas

**First-time mobile shopper (primary)**
- Shops on a mobile device.
- Has not purchased from us before.
- Is willing to buy but does not want to create an account to do so.
- Context, goals, and pain points beyond the above: TBD.

## 4. User Stories

1. As a first-time mobile shopper, I want to check out as a guest so that I can complete my purchase without creating an account.
2. As a first-time mobile shopper, I want to enter my payment and delivery details during guest checkout so that my order is placed and fulfilled.
3. As a first-time mobile shopper, I want to be offered the option to create an account (optional, not required) so that I can save my details for future orders. *(Whether this is offered, and when, is TBD.)*
4. As a returning customer with an account, I want checkout to work as it does today so that my experience is not disrupted.
5. As a product team member, I want to measure mobile checkout conversion for guest and account checkouts so that we can confirm the impact on the success metric.

## 5. Functional Requirements

**Guest checkout entry point**
- FR-1: On mobile, checkout must offer a path to purchase without creating an account.
- FR-2: The account-creation requirement must be removed from the guest path. Exact placement of the guest option (e.g., on the sign-in step) is TBD.

**Guest information capture**
- FR-3: Guest checkout must collect the information required to place and fulfil an order. The specific fields are TBD.
- FR-4: Guest checkout must collect an email address (or other contact method) for order confirmation and updates. Whether this is the sole contact field is TBD.

**Payments**
- FR-5: All payment capture must go through the current payment provider. No new payment provider or payment method is introduced by this work.
- FR-6: Guest orders must be processed through the same payment flow and provider integration as existing orders. Any provider configuration changes required for guest transactions are TBD.

**Order handling**
- FR-7: Guest orders must generate an order confirmation sent to the guest's contact address.
- FR-8: Guest orders must be retrievable by the guest for order status. The mechanism (e.g., order lookup via email and order number) is TBD.

**Account conversion (optional)**
- FR-9: Post-purchase, the guest may be offered the option to create an account using their order details. Whether this is in scope for v1 is TBD.

**Analytics**
- FR-10: Checkout events must be tagged so that guest and account checkouts can be compared on mobile conversion.

**Existing behavior**
- FR-11: Checkout for account holders and desktop users must not change as part of this work. (Confirm whether desktop is in scope: TBD.)

## 6. Non-Functional Requirements

- **Security & compliance:** Guest checkout must meet the same security and compliance requirements as account checkout, including handling of personal data. Specific requirements and any privacy notice changes are TBD.
- **Performance:** Latency targets for the guest checkout flow are TBD.
- **Reliability:** Availability and error-handling targets are TBD.
- **Accessibility:** The guest checkout flow must meet the same accessibility standard as the rest of the mobile experience. Target standard TBD.
- **Localization:** Supported locales and currencies for guest checkout are TBD.
- **Observability:** Guest checkout funnel steps and drop-off points must be instrumented.

## 7. Out of Scope

- **Gift cards** (explicitly excluded from this work).
- Changing or replacing the current payment provider.
- Changing account-based checkout behavior for existing customers, except as required to present the guest option.

Other exclusions (e.g., desktop, app vs. mobile web, guest-to-account merging of past orders) are TBD and should be confirmed.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest (non-account) transactions for our setup. Confirmation required.
- Order management and fulfilment systems: must accept orders without an associated account. Confirmation required.
- Analytics/instrumentation: needed to measure the success metric.
- Design: guest checkout flow designs. Owner TBD.
- Legal/privacy: review of guest data collection. Owner TBD.

**Risks**
- **Fraud exposure:** Guest checkout can increase fraud and chargeback risk without account history. Mitigation TBD.
- **Lower repeat purchase:** Guests without accounts may be harder to retarget or retain. Mitigation (e.g., optional account creation post-purchase) TBD.
- **Metric attribution:** Conversion change may be confounded by other releases during the measurement period. Mitigation TBD.
- **Provider limitations:** If the payment provider restricts guest transactions, the design may need to change.

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. What is the exact definition of "checkout conversion," and over what measurement window will the 2.1% to 2.6% target be evaluated?
2. Does the current payment provider support guest transactions in our setup, and does it require any configuration changes?
3. Is the guest option offered on the existing sign-in step, or as a separate entry point?
4. Which fields are required for guest checkout? Is email the only contact field?
5. Is post-purchase account creation offered in v1, or deferred?
6. How do guests check order status? Is order lookup required in v1?
7. Is desktop in scope, or mobile only?
8. Is the mobile experience native app, mobile web, or both?
9. What are the performance, reliability, and accessibility targets?
10. What are the privacy, data retention, and compliance requirements for guest data? Does the privacy notice need updating?
11. What is the fraud-prevention approach for guest orders, and what is the acceptable risk level?
12. Are there existing guest-to-account data merge needs for shoppers who later create an account?
13. What is the timeline, and who are the named owners (PM, design, engineering, legal)?
14. Who is the author of this PRD?
15. Are there other releases or experiments running during the measurement period that could affect conversion?
