I saved the PRD to `prd_guest_checkout.md`. The full document is below.

I wrote it from your brief without an interview, so some sections are thin. Anything you didn't give me is marked TBD and listed under Open Questions.

---

# Product Requirements Document: Guest Checkout for Mobile Shoppers

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

## 1. Problem Statement
Mobile shoppers abandon checkout because the flow asks them to create or sign in to an account before they can pay. The flow that is meant to be "guest checkout" still asks for an account. First-time mobile shoppers are the group most affected, because they have no existing relationship with us and no reason to register before their first purchase.

Evidence to confirm (not yet provided): abandonment rate at the account step, and the source of the claim that the account prompt is the cause of abandonment.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete payment as a guest, with no account creation or sign-in required.
- Remove the account prompt as a barrier for first-time mobile shoppers.
- Keep payments on our current payment provider.

### Success Metrics
- **Primary metric**: Checkout conversion rate increases from 2.1% (current) to 2.6% (target).
- Measurement window, segmentation (mobile only vs. all platforms), and the exact definition of "checkout conversion" are TBD.
- Guardrail metrics (for example payment failure rate, fraud or chargeback rate) are TBD.

## 3. User Personas
**First-time mobile shopper**
- Shopping on a phone, with no existing account.
- Wants to pay quickly and has no intention of registering for a one-off purchase.
- Abandons when asked to create an account before paying.

## 4. User Stories
1. As a first-time mobile shopper, I want to pay without creating an account, so that I can finish my purchase quickly.
2. As a first-time mobile shopper, I want it to be clear from the start of checkout that I can continue as a guest, so that I don't leave when I expect to be forced to register.
3. As a first-time mobile shopper, I want to receive an order confirmation without an account, so that I know my purchase went through.
4. As the business, I want guest payments to go through our existing payment provider, so that we don't take on a new payment integration.

## 5. Functional Requirements
**Checkout entry**
- FR-1: On mobile, checkout offers a clear "Continue as guest" path that doesn't require account creation or sign-in.
- FR-2: The guest path must not show a blocking account prompt at any step before payment.

**Guest information and payment**
- FR-3: The guest provides only the information needed to fulfil and pay for the order. The exact field list is TBD.
- FR-4: Guest payments are processed through our current payment provider. No new provider is introduced.
- FR-5: The guest can review the order and complete payment on mobile.

**Post-purchase**
- FR-6: After payment, the guest sees an order confirmation. The confirmation channel (on-screen, email, or both) is TBD.
- FR-7: Any offer to create an account is optional and appears only after payment is complete. Whether to include this is TBD.

**Analytics**
- FR-8: Instrument the guest checkout funnel (entry, each step, completion, abandonment) so the primary metric can be measured and compared with the 2.1% baseline.

## 6. Non-Functional Requirements
- **Payments/security**: Guest payments must meet the same security and compliance standards as the existing payment flow. Specific requirements are TBD.
- **Performance**: TBD. No targets have been provided.
- **Accessibility**: TBD.
- **Privacy**: Handling of guest personal data (retention, consent) is TBD.

## 7. Out of Scope
- Gift cards (purchasing or redeeming them in guest checkout).
- Changing or replacing the current payment provider.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: it must support guest (non-account) transactions in the existing integration. To be confirmed.
- Order management, fulfilment, and email systems must handle orders that have no linked account.

**Risks**
- Fraud or chargeback exposure may be higher for guest orders. Mitigation is TBD.
- Without accounts, guests can't easily view order history or get support. Mitigation is TBD.
- The 2.1% to 2.6% goal depends on the account prompt being the main cause of abandonment. Other causes could limit the improvement.
- Gift cards are out of scope, so guest carts that contain them need defined behavior.

## 9. Timeline
TBD. No dates, milestones, or estimates have been provided.

## 10. Open Questions
1. The problem statement says guest checkout "asks for an account." Does a guest option exist today and force registration, or is there no guest option at all?
2. What evidence links abandonment to the account step, for example funnel drop-off data?
3. How is "checkout conversion" defined (numerator and denominator)? Is the 2.1% baseline mobile-only or all platforms? What period does it cover?
4. By when should the 2.6% target be reached, and over what measurement window?
5. What guardrail metrics and thresholds apply, such as fraud, chargebacks, and payment failures?
6. Which fields are required for a guest order?
7. Does the current payment provider fully support guest transactions as integrated?
8. How should a guest cart that includes a gift card be handled, given gift cards are out of scope? Is it blocked, or does it require an account?
9. Should we offer account creation after purchase, and how would guest orders be linked to a later account?
10. Who is the PRD owner and who are the approvers?
11. What is the timeline and what resources are available?
12. What are the privacy, legal, and accessibility requirements?

---

The questions most worth answering first are #1 (what the flow does today), #3 (how conversion is defined) and #8 (gift cards in a guest cart). I can revise the PRD once you have answers.

# Product Requirements Document: Guest Checkout for Mobile Shoppers

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the flow asks them to create or sign in to an account before they can pay. The flow that is meant to be "guest checkout" still asks for an account. First-time mobile shoppers are the group most affected, because they have no existing relationship with us and no reason to register before their first purchase.

Evidence to confirm (not yet provided): abandonment rate at the account step, and the source of the claim that the account prompt is the cause of abandonment. See Open Questions.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete payment as a guest, with no account creation or sign-in required.
- Remove the account prompt as a barrier for first-time mobile shoppers.
- Keep payments on our current payment provider.

### Success Metrics
- **Primary metric**: Checkout conversion rate increases from 2.1% (current) to 2.6% (target).
- Measurement window, segmentation (mobile only vs. all platforms), and the exact definition of "checkout conversion" are TBD (see Open Questions).
- Guardrail metrics (for example payment failure rate, fraud or chargeback rate) are TBD.

## 3. User Personas
**First-time mobile shopper**
- Shopping on a phone, with no existing account.
- Wants to pay quickly and has no intention of registering for a one-off purchase.
- Abandons when asked to create an account before paying.

## 4. User Stories
1. As a first-time mobile shopper, I want to pay without creating an account, so that I can finish my purchase quickly.
2. As a first-time mobile shopper, I want it to be clear from the start of checkout that I can continue as a guest, so that I don't leave when I expect to be forced to register.
3. As a first-time mobile shopper, I want to receive an order confirmation without an account, so that I know my purchase went through.
4. As the business, I want guest payments to go through our existing payment provider, so that we don't take on a new payment integration.

## 5. Functional Requirements
**Checkout entry**
- FR-1: On mobile, checkout offers a clear "Continue as guest" path that doesn't require account creation or sign-in.
- FR-2: The guest path must not show a blocking account prompt at any step before payment.

**Guest information and payment**
- FR-3: The guest provides only the information needed to fulfil and pay for the order. The exact field list is TBD with Design and Engineering.
- FR-4: Guest payments are processed through our current payment provider. No new provider is introduced.
- FR-5: The guest can review the order and complete payment on mobile.

**Post-purchase**
- FR-6: After payment, the guest sees an order confirmation. The confirmation channel (on-screen, email, or both) is TBD.
- FR-7: Any offer to create an account is optional and appears only after payment is complete. Whether to include this is TBD (see Open Questions).

**Analytics**
- FR-8: Instrument the guest checkout funnel (entry, each step, completion, abandonment) so the primary metric can be measured and compared with the 2.1% baseline.

## 6. Non-Functional Requirements
- **Payments/security**: Guest payments must meet the same security and compliance standards as the existing payment flow. Specific requirements are TBD with Security and the payment provider.
- **Performance**: TBD. No targets have been provided.
- **Accessibility**: TBD. Standards to follow are to be confirmed with Design.
- **Privacy**: Handling of guest personal data (retention, consent) is TBD with Legal/Privacy.

## 7. Out of Scope
- Gift cards (purchasing or redeeming them in guest checkout).
- Changing or replacing the current payment provider.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: it must support guest (non-account) transactions in the existing integration. To be confirmed.
- Order management, fulfilment, and email systems must handle orders that have no linked account.

**Risks**
- Fraud or chargeback exposure may be higher for guest orders. Mitigation is TBD.
- Without accounts, guests can't easily view order history or get support. Mitigation is TBD.
- The 2.1% to 2.6% goal depends on the account prompt being the main cause of abandonment. Other causes could limit the improvement.
- Gift cards are out of scope, so guest carts that contain them need defined behavior (see Open Questions).

## 9. Timeline
TBD. No dates, milestones, or estimates have been provided. They should be set with Engineering and Design.

## 10. Open Questions
1. The problem statement says guest checkout "asks for an account." Does a guest option exist today and force registration, or is there no guest option at all?
2. What evidence links abandonment to the account step, for example funnel drop-off data?
3. How is "checkout conversion" defined (numerator and denominator)? Is the 2.1% baseline mobile-only or all platforms? What period does it cover?
4. By when should the 2.6% target be reached, and over what measurement window?
5. What guardrail metrics and thresholds apply, such as fraud, chargebacks, and payment failures?
6. Which fields are required for a guest order?
7. Does the current payment provider fully support guest transactions as integrated?
8. How should a guest cart that includes a gift card be handled, given gift cards are out of scope? Is it blocked, or does it require an account?
9. Should we offer account creation after purchase, and how would guest orders be linked to a later account?
10. Who is the PRD owner and who are the approvers?
11. What is the timeline and what resources are available?
12. What are the privacy, legal, and accessibility requirements?
