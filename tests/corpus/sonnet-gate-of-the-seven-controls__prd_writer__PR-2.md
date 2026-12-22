I saved the PRD to `guest_checkout_prd.md`. I wrote it from your brief without the interview step, so the gaps are marked TBD and collected in the open questions. The full document is below.

---

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are the group most affected. They have no existing relationship with us and little reason to register before their first purchase. The account requirement adds friction at the highest-intent point in the funnel and reduces checkout conversion.

Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase and pay as a guest, with no account creation required.
- Reduce checkout abandonment caused by the account requirement.
- Keep all payment processing with our current payment provider.

### Success Metrics
| Metric | Current | Target |
|---|---|---|
| Checkout conversion (mobile) | 2.1% | 2.6% |

- Measurement window, baseline period and segment definition (mobile only vs. all platforms): TBD.
- Guardrail metrics (e.g., payment failure rate, fraud/chargeback rate, order error rate): TBD.

## 3. User Personas
**Primary: First-time mobile shopper**
- Is visiting on a mobile device and has not bought from us before.
- Has no account and doesn't want to create one just to make a first purchase.
- Wants to pay quickly with minimal steps and little typing.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account, so that I can finish my purchase quickly.
2. As a first-time mobile shopper, I want to see a clear guest option at checkout, so that I don't think an account is mandatory.
3. As a first-time mobile shopper, I want to receive an order confirmation, so that I know my payment went through and can refer to my order.
4. As a business stakeholder, I want guest orders to be processed through our existing payment provider, so that we avoid a payment migration and keep current reconciliation processes.

## 5. Functional Requirements
*The items below are proposed requirements derived from the stated goal. Details marked TBD need confirmation.*

**Checkout entry**
- FR-1: On mobile checkout, users who are not logged in must be offered a "Continue as guest" option. It must be at least as prominent as the sign-in and create-account options.
- FR-2: Choosing guest checkout must not require account creation or a password.

**Guest checkout flow**
- FR-3: The guest flow collects only the information needed to fulfill and pay for the order (e.g., contact info for the confirmation, shipping details, payment details). The exact field list is TBD with Design and Engineering.
- FR-4: Payment for guest orders is processed through our current payment provider, using the existing integration.
- FR-5: After a successful payment, the user sees an order confirmation screen and receives a confirmation sent to the contact info they provided.
- FR-6: Guest orders must be recorded in order management so they can be fulfilled and supported like registered-user orders.

**Error handling**
- FR-7: Payment failures must show a clear message and let the user retry without re-entering the information already provided.

**Analytics**
- FR-8: Instrument the guest checkout funnel (guest option shown, selected, each step, payment success and failure) so the success metric can be measured.

## 6. Non-Functional Requirements
- **Payments/Compliance**: Guest payment handling must follow the same security and compliance standards as the current checkout (e.g., no storage of raw card data outside the payment provider). Specific compliance requirements: TBD with Security/Legal.
- **Privacy**: Guest personal data collection, retention and consent requirements: TBD with Legal.
- **Performance**: The guest flow must perform no worse than the current mobile checkout. Quantified targets: TBD.
- **Usability**: The flow must be fully usable on mobile screen sizes, with mobile-appropriate inputs.
- **Reliability**: Fraud and abuse controls must be at least equivalent to those on the current checkout. Details: TBD.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest flow.
- Changing or migrating away from the current payment provider.
- Items not listed in this document are also not committed. Further exclusions (e.g., desktop guest checkout, post-purchase account creation) are TBD and listed under Open Questions.

## 8. Dependencies & Risks
**Dependencies**
- The current payment provider's integration must support guest (non-account) transactions. This needs confirmation.
- Order management, email/confirmation systems and analytics must handle orders with no linked account.
- Design resources for the mobile guest flow.

**Risks**
- **Fraud/chargebacks**: Guest orders may carry a higher fraud risk because there is no account history. *Mitigation*: use the existing provider's fraud tooling. Details TBD.
- **Reduced account creation**: Fewer shoppers may register, which could affect repeat-purchase and marketing efforts. *Mitigation*: TBD.
- **Support**: Guest customers have no order history to look up. Support needs a way to find guest orders.
- **Target risk**: The 2.6% target may not be achieved by removing the account requirement alone. Other causes of abandonment have not been analyzed here.

## 9. Timeline
TBD. No dates, milestones or estimates have been provided. These need to be set with Product, Design and Engineering.

## 10. Open Questions
1. Who is the PRD owner/author, and who are the Design, Engineering and Legal stakeholders?
2. What is the measurement window and baseline period for the 2.1% → 2.6% target? Does it apply to mobile only or to all platforms?
3. Is the 2.1% figure the mobile checkout conversion rate or the overall rate?
4. What is the target launch date and what milestones are expected?
5. Does the current payment provider support guest transactions with the existing integration? Are any provider changes needed?
6. What is the minimum data set to collect from guests?
7. Should guests be offered account creation after purchase? If so, is it in scope?
8. Does guest checkout apply to mobile web only, to native apps, or both?
9. How will guest orders be looked up for support, returns and order tracking?
10. What guardrail metrics and thresholds apply (fraud, chargebacks, payment failures)?
11. What should happen when a guest enters an email that already has an account?
12. How should a cart that contains gift cards behave in the guest flow, given that gift cards are out of scope?
13. What data about abandonment (e.g., funnel drop-off points) supports the account requirement as the main cause?

---

The only numbers in the document are the ones you gave me: 2.1% and 2.6%. The author, timeline and guardrail targets are TBD. The functional requirements are my proposals based on your goal, so check them with Design and Engineering. The most useful questions to answer first are 2, 3 and 5. They cover how the conversion target is measured and whether your payment provider supports guest transactions.

# Product Requirements Document: Guest Checkout for Mobile

**Author**: TBD
**Date**: 2026-12-22
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement
Mobile shoppers abandon checkout because the current flow asks them to create an account before they can pay. First-time mobile shoppers are the group most affected. They have no existing relationship with us and little reason to register before their first purchase. The account requirement adds friction at the highest-intent point in the funnel and reduces checkout conversion.

Current checkout conversion is 2.1%.

## 2. Goals & Success Metrics
### Goals
- Let mobile shoppers complete a purchase and pay as a guest, with no account creation required.
- Reduce checkout abandonment caused by the account requirement.
- Keep all payment processing with our current payment provider.

### Success Metrics
| Metric | Current | Target |
|---|---|---|
| Checkout conversion (mobile) | 2.1% | 2.6% |

- Measurement window, baseline period and segment definition (mobile only vs. all platforms): TBD (see Open Questions).
- Guardrail metrics (e.g., payment failure rate, fraud/chargeback rate, order error rate): TBD.

## 3. User Personas
**Primary: First-time mobile shopper**
- Is visiting on a mobile device and has not bought from us before.
- Has no account and doesn't want to create one just to make a first purchase.
- Wants to pay quickly with minimal steps and little typing.

## 4. User Stories
1. As a first-time mobile shopper, I want to check out without creating an account, so that I can finish my purchase quickly.
2. As a first-time mobile shopper, I want to see a clear guest option at checkout, so that I don't think an account is mandatory.
3. As a first-time mobile shopper, I want to receive an order confirmation, so that I know my payment went through and can refer to my order.
4. As a business stakeholder, I want guest orders to be processed through our existing payment provider, so that we avoid a payment migration and keep current reconciliation processes.

## 5. Functional Requirements
*Note: The items below are proposed requirements derived from the stated goal. Details marked TBD need confirmation.*

**Checkout entry**
- FR-1: On mobile checkout, users who are not logged in must be offered a "Continue as guest" option. It must be at least as prominent as the sign-in and create-account options.
- FR-2: Choosing guest checkout must not require account creation or a password.

**Guest checkout flow**
- FR-3: The guest flow collects only the information needed to fulfill and pay for the order (e.g., contact info for the confirmation, shipping details, payment details). The exact field list is TBD with Design and Engineering.
- FR-4: Payment for guest orders is processed through our current payment provider, using the existing integration.
- FR-5: After a successful payment, the user sees an order confirmation screen and receives a confirmation sent to the contact info they provided.
- FR-6: Guest orders must be recorded in order management so they can be fulfilled and supported like registered-user orders.

**Error handling**
- FR-7: Payment failures must show a clear message and let the user retry without re-entering the information already provided.

**Analytics**
- FR-8: Instrument the guest checkout funnel (guest option shown, selected, each step, payment success and failure) so the success metric can be measured.

## 6. Non-Functional Requirements
- **Payments/Compliance**: Guest payment handling must follow the same security and compliance standards as the current checkout (e.g., no storage of raw card data outside the payment provider). Specific compliance requirements: TBD with Security/Legal.
- **Privacy**: Guest personal data collection, retention and consent requirements: TBD with Legal.
- **Performance**: The guest flow must perform no worse than the current mobile checkout. Quantified targets: TBD.
- **Usability**: The flow must be fully usable on mobile screen sizes, with mobile-appropriate inputs.
- **Reliability**: Fraud and abuse controls must be at least equivalent to those on the current checkout. Details: TBD.

## 7. Out of Scope
- Gift cards (purchase or redemption) in the guest flow.
- Changing or migrating away from the current payment provider.
- Items not listed in this document are also not committed. Further exclusions (e.g., desktop guest checkout, post-purchase account creation) are TBD and listed under Open Questions.

## 8. Dependencies & Risks
**Dependencies**
- The current payment provider's integration must support guest (non-account) transactions. This needs confirmation.
- Order management, email/confirmation systems and analytics must handle orders with no linked account.
- Design resources for the mobile guest flow.

**Risks**
- **Fraud/chargebacks**: Guest orders may carry a higher fraud risk because there is no account history. *Mitigation*: use the existing provider's fraud tooling. Details TBD.
- **Reduced account creation**: Fewer shoppers may register, which could affect repeat-purchase and marketing efforts. *Mitigation*: TBD (see Open Questions).
- **Support**: Guest customers have no order history to look up. Support needs a way to find guest orders.
- **Target risk**: The 2.6% target may not be achieved by removing the account requirement alone. Other causes of abandonment have not been analyzed here.

## 9. Timeline
TBD. No dates, milestones or estimates have been provided. These need to be set with Product, Design and Engineering.

## 10. Open Questions
1. Who is the PRD owner/author, and who are the Design, Engineering and Legal stakeholders?
2. What is the measurement window and baseline period for the 2.1% → 2.6% target? Does it apply to mobile only or to all platforms?
3. Is the 2.1% figure the mobile checkout conversion rate or the overall rate?
4. What is the target launch date and what milestones are expected?
5. Does the current payment provider support guest transactions with the existing integration? Are any provider changes needed?
6. What is the minimum data set to collect from guests?
7. Should guests be offered account creation after purchase? If so, is it in scope?
8. Does guest checkout apply to mobile web only, to native apps, or both?
9. How will guest orders be looked up for support, returns and order tracking?
10. What guardrail metrics and thresholds apply (fraud, chargebacks, payment failures)?
11. What should happen when a guest enters an email that already has an account?
12. How should a cart that contains gift cards behave in the guest flow, given that gift cards are out of scope?
13. What data about abandonment (e.g., funnel drop-off points) supports the account requirement as the main cause?

