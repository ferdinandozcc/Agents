I saved the PRD to `guest-checkout-prd.md`. Here is the full document.

---

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

## 1. Problem Statement
Mobile shoppers abandon checkout because the flow asks them to create an account before they can pay. First-time mobile shoppers have no existing relationship with us, so being asked to register at the point of purchase adds friction and causes them to leave. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Reduce checkout abandonment caused by the account requirement.
- Keep payments on our current payment provider.

### Success Metrics
- **Primary**: Checkout conversion increases from 2.1% to 2.6%.
- Measurement window, segment definition (mobile only vs. all traffic) and baseline period: TBD.
- Secondary and guardrail metrics (e.g., payment failure rate, order error rate): TBD.

## 3. User Personas
**First-time mobile shopper**
- Shops on a phone and has not bought from us before.
- Has no account and wants to pay quickly.
- Is put off by being asked to register before paying.

## 4. User Stories
- As a first-time mobile shopper, I want to pay without creating an account, so that I can finish my purchase quickly.
- As a first-time mobile shopper, I want to see the guest option clearly at the start of checkout, so that I don't think an account is mandatory.
- As a first-time mobile shopper, I want an order confirmation after paying as a guest, so that I know my purchase went through.
- As a product team member, I want guest orders to be identifiable in analytics, so that we can measure the conversion impact.

## 5. Functional Requirements
Items marked *(assumption)* were not in your brief and need confirmation.
1. Checkout on mobile must offer a "Continue as guest" option, and it must not require account creation or login to place an order.
2. A guest must be able to enter the information needed to fulfil the order (shipping details, contact details) and pay.
3. Guest payments must be processed through our current payment provider. No new provider or payment integration is introduced.
4. After a successful guest payment, the user sees an order confirmation. *(assumption: a confirmation is also sent to the contact info provided; channel TBD)*
5. Guest orders must be tagged so they can be tracked in analytics and conversion reporting. *(assumption)*
6. Existing account holders can still log in and check out as before. *(assumption)*
7. Whether to offer account creation after purchase is TBD.

## 6. Non-Functional Requirements
- **Payments/security**: Payment handling must follow the current provider's integration and our existing security and compliance practices. Specific requirements: TBD.
- **Performance**: The guest flow should perform at least as well as the current mobile checkout. Specific targets: TBD.
- **Privacy**: Collection and retention of guest personal data must comply with applicable privacy requirements. Details: TBD.
- **Analytics**: Funnel events must capture guest checkout starts, drop-offs and completions.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest checkout flow.
- Changing payment providers.

Anything else (e.g., desktop guest checkout, saved payment methods for guests) isn't covered by your brief and is TBD.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: guest transactions must be supported by the existing integration (to be confirmed).
- Analytics instrumentation to measure conversion.

**Risks**
- Guest orders may have different fraud or payment-failure profiles. Mitigation: TBD.
- Without an account, order tracking, returns and support may be harder. Mitigation: TBD.
- Fewer account sign-ups may affect downstream marketing or retention. Mitigation: TBD.
- The account requirement may not be the only cause of abandonment, so this change alone may not reach the conversion target.

## 9. Timeline
TBD. No dates, estimates or milestones were provided.

## 10. Open Questions
1. Is the 2.1% baseline for mobile only or all traffic? What period was it measured over?
2. What is the time frame for reaching 2.6%?
3. What guardrail metrics should we track (payment failures, fraud, refunds)?
4. What information must be collected from guests, and how will confirmation and order-status communication be sent?
5. Should guests be offered account creation after purchase?
6. Does the current payment provider's integration fully support guest transactions?
7. How will guests handle returns, order tracking and support?
8. Is the scope mobile web, a native app, or both?
9. What are the privacy and data-retention requirements for guest data?
10. Who is the author/owner, and what are the timeline and resourcing?
11. How should guest checkout behave when a cart contains a gift card, given gift cards are out of scope?

---

I wrote this from your brief without a full interview. Anything you didn't specify is marked TBD or *(assumption)*, and I added no numbers beyond the 2.1% and 2.6% you gave me. The open questions most worth answering first are 1, 6 and 8: the baseline definition, provider support for guest transactions, and mobile web vs. native app.

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the flow asks them to create an account before they can pay. First-time mobile shoppers have no existing relationship with us, so being asked to register at the point of purchase adds friction and causes them to leave. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Reduce checkout abandonment caused by the account requirement.
- Keep payments on our current payment provider.

### Success Metrics
- **Primary**: Checkout conversion increases from 2.1% to 2.6%.
- Measurement window, segment definition (mobile only vs. all traffic) and baseline period: TBD (see Open Questions).
- Secondary and guardrail metrics (e.g., payment failure rate, order error rate): TBD.

## 3. User Personas
**First-time mobile shopper**
- Shops on a phone and has not bought from us before.
- Has no account and wants to pay quickly.
- Is put off by being asked to register before paying.

## 4. User Stories
- As a first-time mobile shopper, I want to pay without creating an account, so that I can finish my purchase quickly.
- As a first-time mobile shopper, I want to see the guest option clearly at the start of checkout, so that I don't think an account is mandatory.
- As a first-time mobile shopper, I want an order confirmation after paying as a guest, so that I know my purchase went through.
- As a product team member, I want guest orders to be identifiable in analytics, so that we can measure the conversion impact.

## 5. Functional Requirements
Items marked *(assumption)* were not specified in the brief and need confirmation.

1. Checkout on mobile must offer a "Continue as guest" option, and it must not require account creation or login to place an order.
2. A guest must be able to enter the information needed to fulfil the order (shipping details, contact details) and pay.
3. Guest payments must be processed through our current payment provider. No new provider or payment integration is introduced.
4. After a successful guest payment, the user sees an order confirmation. *(assumption: a confirmation is also sent to the contact info provided; channel TBD)*
5. Guest orders must be tagged so they can be tracked in analytics and conversion reporting. *(assumption)*
6. Existing account holders can still log in and check out as before. *(assumption)*
7. Whether to offer account creation after purchase is TBD (see Open Questions).

## 6. Non-Functional Requirements
- **Payments/security**: Payment handling must follow the current provider's integration and our existing security and compliance practices. Specific requirements: TBD.
- **Performance**: The guest flow should perform at least as well as the current mobile checkout. Specific targets: TBD.
- **Privacy**: Collection and retention of guest personal data must comply with applicable privacy requirements. Details: TBD.
- **Analytics**: Funnel events must capture guest checkout starts, drop-offs and completions.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest checkout flow.
- Changing payment providers.

Anything else (e.g., desktop guest checkout, saved payment methods for guests) is not covered by the brief and is TBD (see Open Questions).

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: guest transactions must be supported by the existing integration (to be confirmed).
- Analytics instrumentation to measure conversion.

**Risks**
- Guest orders may have different fraud or payment-failure profiles. Mitigation: TBD.
- Without an account, order tracking, returns and support may be harder. Mitigation: TBD.
- Fewer account sign-ups may affect downstream marketing or retention. Mitigation: TBD.
- The account requirement may not be the only cause of abandonment, so the conversion target may not be reached from this change alone.

## 9. Timeline
TBD. No dates, estimates or milestones were provided.

## 10. Open Questions
1. Is the 2.1% baseline for mobile only or all traffic? What period was it measured over?
2. What is the time frame for reaching 2.6%?
3. What guardrail metrics should we track (payment failures, fraud, refunds)?
4. What information must be collected from guests, and how will confirmation and order-status communication be sent?
5. Should guests be offered account creation after purchase?
6. Does the current payment provider's integration fully support guest transactions?
7. How will guests handle returns, order tracking and support?
8. Is the scope mobile web, a native app, or both?
9. What are the privacy and data-retention requirements for guest data?
10. Who is the author/owner, and what are the timeline and resourcing?
11. How should guest checkout behave when a cart contains a gift card, given gift cards are out of scope?
