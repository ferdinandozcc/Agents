I saved the PRD to `prd_guest_checkout_mobile.md`. I skipped the interview and drafted it from what you gave me, so the gaps are marked TBD. The full document is below.

---

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD | **Date**: 2026-12-27 | **Status**: Draft | **Version**: 1.0

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are most affected, since they have no existing relationship with the brand and no account to sign in to. Forcing account creation at the point of payment adds friction and loses sales that were otherwise ready to complete.

## 2. Goals & Success Metrics
**Goals**
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Reduce checkout abandonment caused by the account requirement.
- Deliver this using the existing payment provider, with no change of provider.

**Success Metrics**

| Metric | Current | Target |
|---|---|---|
| Checkout conversion | 2.1% | 2.6% |

- Measurement window, segment definition (mobile only vs. all platforms) and baseline data source: TBD.
- Guardrail metrics (payment failure rate, fraud/chargeback rate, order error rate): TBD.

## 3. User Personas
**First-time mobile shopper (primary)**
- Shops on a phone browser or app and has never purchased from us before.
- Wants to pay quickly and has no reason to commit to an account yet.
- Abandons when asked to register before paying.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account so that I can complete my purchase quickly.
2. As a guest shopper, I want to enter my shipping and payment details once and pay securely so that I can finish in a single session.
3. As a guest shopper, I want an order confirmation so that I can verify my purchase and track it.
4. As a guest shopper, I want the option to create an account after my purchase so that I can save my details for next time (optional, pending open questions).

## 5. Functional Requirements

| ID | Requirement |
|---|---|
| FR-1 | The mobile checkout must offer a clear "Continue as guest" option, so that account creation is not required to pay. |
| FR-2 | A guest must be able to complete the full checkout (cart, shipping details, payment, order placement) without creating an account or signing in. |
| FR-3 | Guest payments must be processed through the current payment provider. |
| FR-4 | The guest checkout must collect only the information required to fulfill and pay for the order. Exact fields: TBD. |
| FR-5 | On success, the guest must see an order confirmation screen and receive confirmation through a contact channel they provided. Channel and content: TBD. |
| FR-6 | Returning customers must still be able to sign in at checkout. |
| FR-7 | Guest orders must be recorded in order management so that fulfillment and customer support can handle them like other orders. |
| FR-8 | Checkout analytics must distinguish guest from account checkouts so the conversion metric can be measured. |

**Key flow (guest, mobile):**
1. Shopper adds items to the cart and starts checkout.
2. Shopper chooses "Continue as guest."
3. Shopper enters shipping and contact details.
4. Shopper enters payment details and places the order (current provider).
5. Shopper sees the confirmation screen and receives a confirmation message.

Edge cases and error states (payment failure, session timeout, duplicate orders, guest email already tied to an existing account): TBD with design and engineering.

## 6. Non-Functional Requirements
- **Security/compliance:** Payment data handling must keep the same standards as the current checkout. Specific compliance requirements: TBD.
- **Performance:** The guest flow must not be slower than the current mobile checkout. Specific thresholds: TBD.
- **Usability:** The flow must be optimized for mobile screens and touch input. Accessibility standard: TBD.
- **Privacy:** Guest data collection and retention must follow existing privacy policy. Details: TBD.
- **Reliability:** Guest checkout must have the same payment reliability as the existing flow.

## 7. Out of Scope
- Gift cards (purchase or redemption) in guest checkout.
- Changing payment providers.
- Anything not stated in this document is not committed. Items such as desktop-specific work or loyalty enrollment need explicit confirmation before inclusion.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: guest transactions must be supported by the existing integration.
- Order management, fulfillment and customer support tooling must handle orders without an account.
- Analytics instrumentation for guest vs. account checkout.

**Risks**
- Fraud or chargeback exposure may increase without account-based identity. Mitigation: TBD.
- Fewer account sign-ups, which could affect repeat-purchase and marketing goals. Mitigation (e.g., post-purchase account creation): TBD.
- Duplicate customer records when guests later register.
- The conversion target may not be reached from this change alone. Other conversion factors are not addressed here.

## 9. Timeline
TBD. No dates, estimates or milestones have been provided. They need to be set with engineering and design.

## 10. Open Questions
1. Is the 2.1% to 2.6% conversion measured on mobile only or across all platforms? Over what time window, and what is the source of the baseline?
2. What is the target date or release window?
3. Who is the author and owner, and who are the engineering and design leads?
4. Which fields are required for a guest order?
5. Should guests be offered account creation after purchase?
6. How should a guest whose email matches an existing account be handled?
7. Does the current payment provider's integration fully support guest transactions, or does it need changes?
8. What fraud-prevention measures are needed for guest orders?
9. What guardrail metrics and thresholds should we track?
10. Does this apply to both the mobile web and native app, or only one?
11. Should the rollout be phased or an A/B test?
12. How will gift cards be handled if they're in a guest's cart (e.g., block, hide or remove)?

---

I used only your numbers (2.1% and 2.6%) and invented no timelines or targets. If you answer the open questions, especially 1, 4, 7 and 10, I can tighten the requirements and update the file.

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-27
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are most affected, since they have no existing relationship with the brand and no account to sign in to. Forcing account creation at the point of payment adds friction and loses sales that were otherwise ready to complete.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Reduce checkout abandonment caused by the account requirement.
- Deliver this using the existing payment provider, with no change of provider.

### Success Metrics
| Metric | Current | Target |
|---|---|---|
| Checkout conversion | 2.1% | 2.6% |

- Measurement window, segment definition (mobile only vs. all platforms) and baseline data source: TBD (see Open Questions).
- Guardrail metrics (e.g., payment failure rate, fraud/chargeback rate, order error rate): TBD.

## 3. User Personas
**First-time mobile shopper (primary)**
- Shops on a phone browser or app and has never purchased from us before.
- Wants to pay quickly and has no reason to commit to an account yet.
- Abandons when asked to register before paying.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account so that I can complete my purchase quickly.
2. As a guest shopper, I want to enter my shipping and payment details once and pay securely so that I can finish in a single session.
3. As a guest shopper, I want an order confirmation so that I can verify my purchase and track it.
4. As a guest shopper, I want the option to create an account after my purchase so that I can save my details for next time (optional; see Open Questions).

## 5. Functional Requirements
| ID | Requirement |
|---|---|
| FR-1 | The mobile checkout must offer a clear "Continue as guest" option, so that account creation is not required to pay. |
| FR-2 | A guest must be able to complete the full checkout (cart, shipping details, payment, order placement) without creating an account or signing in. |
| FR-3 | Guest payments must be processed through the current payment provider. |
| FR-4 | The guest checkout must collect only the information required to fulfill and pay for the order. Exact fields: TBD. |
| FR-5 | On success, the guest must see an order confirmation screen and receive confirmation through a contact channel they provided. Channel and content: TBD. |
| FR-6 | Returning customers must still be able to sign in at checkout. |
| FR-7 | Guest orders must be recorded in order management so that fulfillment and customer support can handle them like other orders. |
| FR-8 | Checkout analytics must distinguish guest from account checkouts so the conversion metric can be measured. |

Key user flow (guest, mobile):
1. Shopper adds items to the cart and starts checkout.
2. Shopper chooses "Continue as guest."
3. Shopper enters shipping and contact details.
4. Shopper enters payment details and places the order (current provider).
5. Shopper sees the confirmation screen and receives a confirmation message.

Edge cases and error states (payment failure, session timeout, duplicate orders, guest email already tied to an existing account): TBD with design and engineering.

## 6. Non-Functional Requirements
- **Security/compliance:** Payment data handling must keep the same standards as the current checkout. Specific compliance requirements: TBD.
- **Performance:** The guest flow must not be slower than the current mobile checkout. Specific thresholds: TBD.
- **Usability:** The flow must be optimized for mobile screens and touch input. Accessibility standard: TBD.
- **Privacy:** Guest data collection and retention must follow existing privacy policy. Details: TBD.
- **Reliability:** Guest checkout must have the same payment reliability as the existing flow.

## 7. Out of Scope
- Gift cards (purchase or redemption) in guest checkout.
- Changing payment providers.
- Anything not stated in this document is not committed. Items such as desktop-specific work or loyalty enrollment need explicit confirmation before inclusion.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: guest transactions must be supported by the existing integration.
- Order management, fulfillment and customer support tooling must handle orders without an account.
- Analytics instrumentation for guest vs. account checkout.

**Risks**
- Fraud or chargeback exposure may increase without account-based identity. Mitigation: TBD.
- Fewer account sign-ups, which could affect repeat-purchase and marketing goals. Mitigation (e.g., post-purchase account creation): TBD.
- Duplicate customer records when guests later register.
- The conversion target may not be reached from this change alone. Other conversion factors are not addressed here.

## 9. Timeline
TBD. No dates, estimates or milestones have been provided. They need to be set with engineering and design.

## 10. Open Questions
1. Is the 2.1% to 2.6% conversion measured on mobile only or across all platforms? Over what time window, and what is the source of the baseline?
2. What is the target date or release window?
3. Who is the author and owner, and who are the engineering and design leads?
4. Which fields are required for a guest order?
5. Should guests be offered account creation after purchase?
6. How should a guest whose email matches an existing account be handled?
7. Does the current payment provider's integration fully support guest transactions, or does it need changes?
8. What fraud-prevention measures are needed for guest orders?
9. What guardrail metrics and thresholds should we track?
10. Does this apply to both the mobile web and native app, or only one?
11. Should the rollout be phased or an A/B test?
12. How will gift cards be handled if they're in a guest's cart (e.g., block, hide or remove)?
