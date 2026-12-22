I saved the PRD to `guest-checkout-prd.md`. The full text is below.

You asked me to write it straight away, so I skipped the interview. Anything you didn't tell me is marked TBD or *(assumption)*, and I collected those items under Open Questions. I used only your figures and added no timelines or targets.

---

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD | **Date**: 2026-12-22 | **Status**: Draft | **Version**: 1.0

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are most affected. They have no existing account and no established trust or loyalty with us. Forcing account creation at the moment of purchase adds friction and leads to lost orders.

I don't yet have evidence for this: the abandonment rate attributable to the account wall, the number of affected sessions, or user feedback. See Open Questions.

## 2. Goals & Success Metrics
**Goals**
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Remove the account-creation requirement as a barrier in the mobile checkout flow.
- Keep payment processing on our current payment provider.

**Success Metrics**
| Metric | Current | Target |
|---|---|---|
| Checkout conversion (primary) | 2.1% | 2.6% |

The measurement window, the platform scope (mobile only or all), and the exact definition of "checkout conversion" are TBD. Secondary and guardrail metrics are also TBD.

## 3. User Personas
**Primary: First-time mobile shopper**
- Shops on a mobile device and is buying from us for the first time.
- Has no account with us and wants to pay quickly.
- Is reluctant to commit to creating an account before completing a purchase.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out as a guest so that I can pay without creating an account.
2. As a first-time mobile shopper, I want the guest option to be obvious when I start checkout so that I don't abandon when I think an account is required.
3. As a first-time mobile shopper, I want to receive an order confirmation after paying as a guest so that I know my purchase went through.
4. As a business stakeholder, I want guest payments to run through our existing payment provider so that we avoid a payments migration.

## 5. Functional Requirements
*(assumption)* marks items you didn't specify.

- **FR-1**: On mobile, checkout offers a clear "Continue as guest" option. The user doesn't have to sign in or register to proceed.
- **FR-2**: Existing account holders can still sign in from checkout. *(assumption)*
- **FR-3**: A guest provides only the information needed to fulfil and pay for the order. The field list is TBD.
- **FR-4**: Guest payments are processed through our current payment provider. No provider change is in scope.
- **FR-5**: After successful payment, the guest sees an order confirmation screen. *(assumption)* Confirmation by a channel such as email is TBD.
- **FR-6**: Failed payments return the guest to the payment step with an actionable error. The cart and entered details are preserved. *(assumption)*
- **FR-7**: Whether to offer account creation after purchase is TBD. It must not block or interrupt the guest payment flow.
- **FR-8**: Instrument the checkout funnel (checkout start, guest option selected, payment submitted, order completed) so conversion can be measured for guest and non-guest users.

## 6. Non-Functional Requirements
- **Payments/security**: Guest checkout meets the same payment security and compliance standards as the current checkout. Payment data handling stays with the current provider. Specific compliance requirements are TBD.
- **Privacy**: Collection and retention of guest personal data follow existing policy. Specific requirements are TBD.
- **Performance**: Guest checkout is no slower than the current mobile checkout. Thresholds are TBD.
- **Usability**: The flow works on mobile screen sizes. Supported devices, browsers and apps are TBD.
- **Reliability**: Guest orders reach the same fulfilment and order-management systems as account orders. *(assumption)*

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest checkout flow.
- Changing payment providers.
- Anything not listed above has no defined scope yet. Confirm in Open Questions.

## 8. Dependencies & Risks
**Dependencies**
- The current payment provider must support guest/no-account transactions with the existing integration.
- Order management, fulfilment and customer communication systems may assume an account exists.
- Analytics instrumentation is needed to measure conversion.

**Risks**
- Fraud or chargeback exposure may increase without account-based identity. Mitigation is TBD.
- Guests who can't view order history or track orders may generate more support contacts. Mitigation is TBD.
- Guest purchases may reduce account sign-ups, which affects retention and marketing. Impact is TBD.
- The conversion target may not be reached if the account wall isn't the main cause of abandonment. Validate with funnel data.
- Systems that assume an account for every order may break.

## 9. Timeline
TBD. No dates, milestones or estimates have been provided. Design, engineering and QA estimates are needed before a timeline can be set.

## 10. Open Questions
1. What is the measurement window for the 2.1% → 2.6% target, and does it cover mobile only or all platforms? How is "checkout conversion" defined (numerator and denominator)?
2. What data shows the account wall is the main cause of abandonment (funnel drop-off, session recordings, user feedback)?
3. What is the target launch date, and who owns design, engineering and QA?
4. Which fields are required from a guest (email, shipping address, phone, etc.)?
5. Should guests be offered account creation after purchase? Should guest orders be linked to an existing account if the email matches?
6. How will guests track or manage orders (confirmation email, order lookup)?
7. Does the current payment provider's integration support guest transactions without changes?
8. What fraud-prevention and compliance requirements apply to guest orders?
9. Are returning users with accounts affected? Should guest checkout also apply on desktop?
10. Which guardrail metrics will we monitor (payment failures, fraud/chargebacks, support contacts)?
11. Who is the PRD author and approver?

---

Questions 1–3 (metric definition, evidence, timeline) and 7 (provider support for guest transactions) are the most important to answer before design and engineering start.

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are most affected: they have no existing account and no established trust or loyalty with us. Forcing account creation at the moment of purchase adds friction and leads to lost orders.

Evidence (abandonment rate attributable to the account wall, volume of affected sessions, qualitative feedback) has not yet been provided. See Open Questions.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Remove the account-creation requirement as a barrier in the mobile checkout flow.
- Keep payment processing on our current payment provider.

### Success Metrics
| Metric | Current | Target |
|---|---|---|
| Checkout conversion (primary) | 2.1% | 2.6% |

- Measurement window, platform scope for the metric (mobile only vs. all), and the exact definition of "checkout conversion" are TBD (see Open Questions).
- Secondary and guardrail metrics (e.g., payment failure rate, order error rate, support contacts) are TBD.

## 3. User Personas
**Primary: First-time mobile shopper**
- Shops on a mobile device and is buying from us for the first time.
- Has no account with us and wants to pay quickly.
- Is reluctant to commit to creating an account before they have completed a purchase.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out as a guest so that I can pay without creating an account.
2. As a first-time mobile shopper, I want the guest option to be obvious when I start checkout so that I don't abandon when I think an account is required.
3. As a first-time mobile shopper, I want to receive an order confirmation after paying as a guest so that I know my purchase went through.
4. As a business stakeholder, I want guest payments to run through our existing payment provider so that we avoid a payments migration.

## 5. Functional Requirements
Items marked *(assumption)* were not specified and need confirmation.

**Checkout entry**
- FR-1: On mobile, the checkout flow offers a clear "Continue as guest" option, and the user is not required to sign in or register to proceed.
- FR-2: Existing account holders can still sign in from checkout. *(assumption)*

**Guest checkout flow**
- FR-3: A guest can complete checkout by providing only the information needed to fulfil and pay for the order. The exact field list is TBD.
- FR-4: Guest payments are processed through our current payment provider. No provider change is in scope.
- FR-5: After successful payment, the guest sees an order confirmation screen. *(assumption)* Confirmation by a channel such as email is TBD.
- FR-6: Failed payments return the guest to the payment step with an actionable error, and the cart and entered details are preserved. *(assumption)*

**Account handling**
- FR-7: Whether to offer account creation after purchase is TBD (open question). It must not block or interrupt the guest payment flow.

**Analytics**
- FR-8: Instrument the checkout funnel (checkout start, guest option selected, payment submitted, order completed) so that checkout conversion can be measured for guest and non-guest users.

## 6. Non-Functional Requirements
- **Payments/security**: Guest checkout must meet the same payment security and compliance standards as the current checkout. Payment data handling stays with the current provider. Specific compliance requirements are TBD.
- **Privacy**: Guest personal data collection and retention must follow existing policy. Specific requirements are TBD.
- **Performance**: Guest checkout should be no slower than the current mobile checkout. Specific thresholds are TBD.
- **Usability**: The flow must be usable on mobile screen sizes. Supported devices, browsers and apps are TBD.
- **Reliability**: Guest orders must reach the same fulfilment and order-management systems as account orders. *(assumption)*

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest checkout flow.
- Changing payment providers.
- Items not listed above are not yet defined as in or out of scope. Confirm in Open Questions.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: confirm that it supports guest/no-account transactions with the existing integration.
- Order management, fulfilment and customer communication systems that may assume an account exists.
- Analytics instrumentation to measure conversion.

**Risks**
- Fraud or chargeback exposure may increase without account-based identity. Mitigation is TBD.
- Guests who can't view order history or track orders may generate more support contacts. Mitigation is TBD.
- Guest purchases may reduce account sign-ups, which affects downstream goals such as retention and marketing. Impact is TBD.
- The conversion target may not be reached if account creation is not the main cause of abandonment. Validate with funnel data.
- Systems that assume an account for each order may break.

## 9. Timeline
TBD. No dates, milestones or estimates have been provided. Design, engineering and QA estimates are required before a timeline can be set.

## 10. Open Questions
1. What is the measurement window for the 2.1% → 2.6% conversion target, and does it cover mobile only or all platforms? How is "checkout conversion" defined (denominator and numerator)?
2. What data shows that the account wall is the main cause of abandonment (funnel drop-off, session recordings, user feedback)?
3. What is the target launch date, and who owns design, engineering and QA?
4. Which fields are required from a guest (email, shipping address, phone, etc.)?
5. Should guests be offered account creation after purchase? Should guest orders be linked to an account if the email matches an existing one?
6. How will guests track or manage orders (confirmation email, order lookup)?
7. Does the current payment provider's integration support guest transactions without changes?
8. What fraud-prevention and compliance requirements apply to guest orders?
9. Are returning users with accounts affected? Should guest checkout also apply on desktop?
10. Which guardrail metrics will we monitor (payment failures, fraud/chargebacks, support contacts)?
11. Who is the PRD author and approver?
