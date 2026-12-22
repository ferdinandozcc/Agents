I saved the PRD to `guest-checkout-prd.md`. The full text is below.

You told me to write it now, so I skipped the interview. Anything you didn't give me is marked **TBD** or flagged as an assumption, and it's listed in the open questions.

---

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

## 1. Problem Statement
Mobile shoppers abandon checkout because the flow asks them to create an account before they can pay. First-time mobile shoppers are hit hardest. They have no account and no relationship with us, so the requirement is a barrier at the point of purchase. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
**Goals**
- Let mobile shoppers pay as a guest, with no account required.
- Reduce checkout abandonment caused by the account requirement.
- Keep payments with our current provider.

**Success Metrics**

| Metric | Baseline | Target |
|---|---|---|
| Checkout conversion | 2.1% | 2.6% |

- The measurement window, the segment definition (all mobile or first-time mobile only) and the target date are TBD.
- Guardrail metrics are TBD. Examples are payment failure rate, refund and fraud rate, and confirmation delivery.

## 3. User Personas
**Primary: first-time mobile shopper.** This person shops on a phone and has no account with us. They want to pay quickly without committing to registration, and they abandon when asked to register first.

Secondary personas, such as returning shoppers with accounts, are TBD.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account, so I can buy quickly.
2. As a first-time mobile shopper, I want to enter shipping and payment details once and pay, so registration doesn't block me.
3. As a guest, I want an order confirmation, so I know my purchase went through.
4. As a returning shopper, I want to still sign in at checkout, so existing behavior isn't lost. *(Assumed.)*

## 5. Functional Requirements
You didn't specify detailed user flows. These requirements are proposed from your goal and need confirmation.
1. **Guest option**: Mobile checkout offers a clear "Continue as guest" path with no account creation or sign-in.
2. **Guest information**: The flow collects only what's needed to fulfil and pay for the order. The field list is TBD.
3. **Payment**: Guest payments run through our current provider, with no provider change.
4. **Order confirmation**: The guest receives confirmation. Channel and content are TBD.
5. **Existing sign-in preserved**: Shoppers with accounts can still sign in. *(Assumed.)*
6. **Analytics**: The guest checkout funnel is instrumented so conversion (2.1% baseline, 2.6% target) can be measured.

## 6. Non-Functional Requirements
- **Payment security and compliance**: Guest checkout meets the same standards as the current checkout. Specifics are TBD.
- **Privacy**: Handling, retention and consent for guest data are TBD.
- **Mobile performance and usability**: Targets are TBD.
- **Accessibility**: TBD.
- **Supported platforms**: Mobile web, iOS and Android are TBD.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest flow.
- Changing payment providers.

Other items, such as desktop guest checkout and post-purchase account creation, are not yet confirmed either way.

## 8. Dependencies & Risks
**Dependencies**
- The current payment provider integration must support guest transactions. This needs confirmation.
- Order management, fulfilment and notification systems must handle orders with no linked account.

**Risks**
- Fraud and chargeback patterns may differ for guest orders. Mitigation is TBD.
- Guests have no order history, which complicates support and order tracking.
- Fewer account sign-ups may affect marketing and retention. Mitigation is TBD.
- The target may be missed if the account requirement isn't the main cause of abandonment. Validate this with funnel data.

## 9. Timeline
TBD. You gave no dates or estimates, so I haven't invented any. Milestones for design, build, test, launch and measurement need to be agreed with design and engineering.

## 10. Open Questions
1. What are the detailed user flows, from cart through payment to confirmation?
2. Which fields must we collect from guests, and which are optional?
3. Which platforms are in scope: mobile web, native apps, or both?
4. Does the 2.6% target cover all mobile traffic or only first-time mobile shoppers? What is the measurement window, and by when should we hit it?
5. Does our current payment provider fully support guest transactions as-is?
6. How will guests get order confirmation, tracking and support?
7. Is post-purchase account creation in or out of scope?
8. Which guardrail metrics and fraud controls do we need?
9. What are the timeline, resourcing and launch plan?
10. Who owns and approves this PRD?

---

If you answer questions 1, 4 and 5 first, I can tighten the requirements and the success metric.

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the checkout flow asks them to create an account before they can pay. First-time mobile shoppers are the group most affected: they have no existing relationship with us and no account to sign in to, so the account requirement adds a barrier at the point of purchase. Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers pay as a guest, with no account creation required.
- Reduce checkout abandonment caused by the account requirement.
- Keep payments on our current payment provider.

### Success Metrics
| Metric | Baseline | Target |
|---|---|---|
| Checkout conversion | 2.1% | 2.6% |

- Measurement window, segment definition (all mobile vs. first-time mobile) and the date by which the target should be met: TBD (see Open Questions).
- Guardrail metrics (e.g., payment failure rate, refund/fraud rate, order-confirmation delivery): TBD.

## 3. User Personas
**Primary: First-time mobile shopper**
- Shops on a phone and has no account with us.
- Wants to pay quickly and not commit to creating an account.
- Abandons when asked to register before paying.

Secondary personas (e.g., returning shoppers with accounts): TBD. See Open Questions.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account, so that I can complete my purchase quickly.
2. As a first-time mobile shopper, I want to enter my shipping and payment details once and pay, so that I'm not blocked by registration.
3. As a guest shopper, I want to receive an order confirmation, so that I know my purchase went through.
4. As a returning shopper with an account, I want to still be able to sign in at checkout, so that existing behavior isn't lost. *(Assumed; to be confirmed.)*

## 5. Functional Requirements
Key user flows were not specified in detail; the following are proposed from the stated goal and need confirmation.

1. **Guest option at checkout**: The mobile checkout presents a clear "Continue as guest" path that does not require account creation or sign-in.
2. **Guest information capture**: The guest flow collects only the information needed to fulfil and pay for the order. The exact field list is TBD.
3. **Payment**: Guest payments are processed through our current payment provider. No provider change or addition.
4. **Order confirmation**: The guest receives confirmation of the order. Channel and content are TBD.
5. **Existing sign-in preserved**: Shoppers who have accounts can still sign in at checkout. *(Assumed.)*
6. **Analytics**: Instrument the guest checkout funnel so checkout conversion (baseline 2.1%, target 2.6%) can be measured.

## 6. Non-Functional Requirements
- **Payment security/compliance**: Guest checkout must meet the same payment security and compliance standards as the current checkout, using the current provider. Specific requirements: TBD.
- **Privacy**: Handling of guest personal data, retention and consent: TBD.
- **Mobile performance and usability**: The guest flow must work well on mobile devices. Specific targets: TBD.
- **Accessibility**: TBD.
- **Supported platforms** (mobile web, iOS app, Android app): TBD.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest checkout flow.
- Changing payment providers.

Anything else (e.g., desktop guest checkout, post-purchase account creation) is not confirmed either way. See Open Questions.

## 8. Dependencies & Risks
**Dependencies**
- Current payment provider: guest transactions must be supported by the existing integration. This needs confirmation.
- Order management, fulfilment and email/notification systems must handle orders with no linked account.

**Risks**
- Fraud or chargebacks may differ for guest orders. Mitigation: TBD.
- Guests have no order history, which may affect support and order tracking.
- Fewer account sign-ups, which may affect marketing and retention. Mitigation: TBD.
- The conversion target may not be reached if account creation isn't the main cause of abandonment. Validate with funnel data.

## 9. Timeline
TBD. No dates or estimates have been provided. Milestones (design, build, test, launch, measurement) need to be agreed with design and engineering.

## 10. Open Questions
1. What are the key user flows in detail, from cart through payment to confirmation?
2. What data must we collect from guests (fields), and what is optional?
3. Which platforms are in scope: mobile web, native apps or both?
4. Is the 2.6% target for all mobile traffic or only first-time mobile shoppers? What is the measurement window, and by when should it be met?
5. Does our current payment provider fully support guest transactions as-is?
6. How will guests get order confirmation and track or get support for orders?
7. Will we offer account creation after purchase? Is it in or out of scope?
8. What guardrail metrics and fraud controls do we need?
9. What are the timeline, resourcing and launch plan?
10. Who is the PRD owner/author and who must approve it?
