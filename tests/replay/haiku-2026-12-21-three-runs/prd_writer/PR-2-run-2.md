I saved the PRD to `mobile_guest_checkout_prd.md`. Items you didn't specify are marked TBD and listed in Open Questions rather than filled in.

---

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers, who have no existing account, hit this requirement at the point of purchase and leave without buying. Checkout conversion is currently 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider. No change to the provider.

### Success Metrics
- **Primary**: Checkout conversion increases from 2.1% (current) to 2.6% (target).
- Measurement window, metric definition of "checkout conversion," and the segment used for the baseline (all mobile traffic vs. first-time mobile shoppers) are TBD (see Open Questions).

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has no account with us.
- Is ready to buy but is unwilling or unable to create an account during checkout.
- Current pain: checkout requires an account, so the user leaves.

## 4. User Stories

- As a first-time mobile shopper, I want to pay as a guest so that I can complete my purchase without creating an account.
- As a first-time mobile shopper, I want to enter my shipping and payment details in a single checkout flow so that buying takes as few steps as possible.
- As a first-time mobile shopper, I want to be told clearly that I can check out as a guest so that I don't abandon the cart thinking an account is required.
- As a first-time mobile shopper who has checked out as a guest, I want to receive my order confirmation and tracking information so that I know the status of my purchase.
- As the business, I want guest orders to be processed by our current payment provider so that payment handling and compliance remain unchanged.

## 5. Functional Requirements

1. **Guest checkout option**: On mobile checkout, shoppers without an account can proceed as a guest. Account creation must not be a required step.
2. **Entry point clarity**: The guest checkout option is visible and labeled at the point where account creation is currently required. Exact placement and copy are TBD (design).
3. **Guest details capture**: Guest checkout collects the information needed to fulfil the order and send confirmations (e.g., contact email, shipping address, payment details). The exact field list is TBD.
4. **Payment via current provider**: All guest payments are processed through the existing payment provider. No new payment provider or payment method is introduced by this feature.
5. **Order confirmation**: Guests receive an order confirmation at the contact email provided. Confirmation content and any order-lookup method for guests are TBD.
6. **Optional account creation after purchase**: Whether guests are offered account creation after purchase is TBD.
7. **Existing account flow preserved**: Shoppers who already have an account keep the current sign-in checkout path. Existing behavior is not removed.
8. **Scope of platforms**: Mobile only. Desktop behavior is not changed by this feature.

## 6. Non-Functional Requirements

- **Payment compliance**: Payment card data handling must stay within the current payment provider's setup. Any change requiring new PCI scope must be reviewed before build. (Review owner: TBD.)
- **Performance**: Guest checkout must not add noticeable latency to the checkout flow. Specific targets: TBD.
- **Reliability**: Guest orders must have the same reliability as account orders. Targets: TBD.
- **Accessibility**: Guest checkout must meet the same accessibility standard as the existing checkout. Standard: TBD.
- **Privacy**: Guest personal data is collected and stored according to our privacy policy. Retention rules for guest data: TBD.
- **Analytics**: Checkout funnel events must distinguish guest from account checkouts so the success metric can be measured. Event spec: TBD.

## 7. Out of Scope

- **Gift cards** (explicitly out of scope for this release).
- Changes to the payment provider or addition of new payment providers/methods.
- Desktop and web checkout changes.
- Changes to the account sign-up or sign-in experience beyond what is needed for guest checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest (non-account) transactions. Confirmation needed (see Open Questions).
- Checkout and order systems: must accept orders without an associated account.
- Analytics: funnel instrumentation to measure checkout conversion by guest vs. account.
- Email/notification service: for guest order confirmations.

**Risks**
- Guest orders may increase fraud exposure, since there is no account history. Mitigation: TBD (risk/fraud review).
- Without an account, guests may be harder to contact or support for order issues. Mitigation: TBD.
- The 2.6% target may not be reached if account friction is not the main cause of abandonment. Validation approach: TBD.
- Guest data handling may raise privacy or compliance questions. Mitigation: privacy review (TBD).

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. **Metric definition**: How is "checkout conversion" defined (sessions vs. users, numerator and denominator)?
2. **Baseline segment**: Is the 2.1% baseline for all mobile shoppers or specifically first-time mobile shoppers?
3. **Measurement window**: Over what period is the 2.6% target to be reached, and how will results be read (e.g., A/B test vs. before/after)?
4. **Payment provider**: Does the current provider support guest transactions as configured today? Are any configuration changes needed?
5. **Required guest fields**: What exact information must a guest provide?
6. **Order lookup**: How do guests check order status without an account (e.g., order number plus email)?
7. **Post-purchase account creation**: Will guests be offered an account after checkout? If so, when and how?
8. **Fraud controls**: What fraud checks apply to guest orders, and who approves them?
9. **Privacy**: What is the retention policy for guest personal data?
10. **Accessibility and performance targets**: What standards apply?
11. **Ownership**: Who is the PRD author, the accountable product owner, and the engineering and design leads?
12. **Timeline**: What are the milestones and target launch date?
13. **Rollout**: Will this launch to all mobile users at once, or be phased/tested first?

---

Before this goes to engineering and design, the highest-priority open questions are 4 (whether the payment provider supports guest transactions as configured today, since the constraint depends on it), 1 and 2 (the metric definition and baseline segment, so the 2.6% target is measured the same way the 2.1% was), and 8 (fraud controls, which the guest flow makes more relevant).

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers, who have no existing account, hit this requirement at the point of purchase and leave without buying. Checkout conversion is currently 2.1%.

## 2. Goals & Success Metrics

### Goals
- Let first-time mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider. No change to the provider.

### Success Metrics
- **Primary**: Checkout conversion increases from 2.1% (current) to 2.6% (target).
- Measurement window, metric definition of "checkout conversion," and the segment used for the baseline (all mobile traffic vs. first-time mobile shoppers) are TBD (see Open Questions).

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has no account with us.
- Is ready to buy but is unwilling or unable to create an account during checkout.
- Current pain: checkout requires an account, so the user leaves.

## 4. User Stories

- As a first-time mobile shopper, I want to pay as a guest so that I can complete my purchase without creating an account.
- As a first-time mobile shopper, I want to enter my shipping and payment details in a single checkout flow so that buying takes as few steps as possible.
- As a first-time mobile shopper, I want to be told clearly that I can check out as a guest so that I don't abandon the cart thinking an account is required.
- As a first-time mobile shopper who has checked out as a guest, I want to receive my order confirmation and tracking information so that I know the status of my purchase.
- As the business, I want guest orders to be processed by our current payment provider so that payment handling and compliance remain unchanged.

## 5. Functional Requirements

1. **Guest checkout option**: On mobile checkout, shoppers without an account can proceed as a guest. Account creation must not be a required step.
2. **Entry point clarity**: The guest checkout option is visible and labeled at the point where account creation is currently required. Exact placement and copy are TBD (design).
3. **Guest details capture**: Guest checkout collects the information needed to fulfil the order and send confirmations (e.g., contact email, shipping address, payment details). The exact field list is TBD.
4. **Payment via current provider**: All guest payments are processed through the existing payment provider. No new payment provider or payment method is introduced by this feature.
5. **Order confirmation**: Guests receive an order confirmation at the contact email provided. Confirmation content and any order-lookup method for guests are TBD.
6. **Optional account creation after purchase**: Whether guests are offered account creation after purchase is TBD.
7. **Existing account flow preserved**: Shoppers who already have an account keep the current sign-in checkout path. Existing behavior is not removed.
8. **Scope of platforms**: Mobile only. Desktop behavior is not changed by this feature.

## 6. Non-Functional Requirements

- **Payment compliance**: Payment card data handling must stay within the current payment provider's setup. Any change requiring new PCI scope must be reviewed before build. (Review owner: TBD.)
- **Performance**: Guest checkout must not add noticeable latency to the checkout flow. Specific targets: TBD.
- **Reliability**: Guest orders must have the same reliability as account orders. Targets: TBD.
- **Accessibility**: Guest checkout must meet the same accessibility standard as the existing checkout. Standard: TBD.
- **Privacy**: Guest personal data is collected and stored according to our privacy policy. Retention rules for guest data: TBD.
- **Analytics**: Checkout funnel events must distinguish guest from account checkouts so the success metric can be measured. Event spec: TBD.

## 7. Out of Scope

- **Gift cards** (explicitly out of scope for this release).
- Changes to the payment provider or addition of new payment providers/methods.
- Desktop and web checkout changes.
- Changes to the account sign-up or sign-in experience beyond what is needed for guest checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider: must support guest (non-account) transactions. Confirmation needed (see Open Questions).
- Checkout and order systems: must accept orders without an associated account.
- Analytics: funnel instrumentation to measure checkout conversion by guest vs. account.
- Email/notification service: for guest order confirmations.

**Risks**
- Guest orders may increase fraud exposure, since there is no account history. Mitigation: TBD (risk/fraud review).
- Without an account, guests may be harder to contact or support for order issues. Mitigation: TBD.
- The 2.6% target may not be reached if account friction is not the main cause of abandonment. Validation approach: TBD.
- Guest data handling may raise privacy or compliance questions. Mitigation: privacy review (TBD).

## 9. Timeline

TBD. No milestones or dates have been set.

## 10. Open Questions

1. **Metric definition**: How is "checkout conversion" defined (sessions vs. users, numerator and denominator)?
2. **Baseline segment**: Is the 2.1% baseline for all mobile shoppers or specifically first-time mobile shoppers?
3. **Measurement window**: Over what period is the 2.6% target to be reached, and how will results be read (e.g., A/B test vs. before/after)?
4. **Payment provider**: Does the current provider support guest transactions as configured today? Are any configuration changes needed?
5. **Required guest fields**: What exact information must a guest provide?
6. **Order lookup**: How do guests check order status without an account (e.g., order number plus email)?
7. **Post-purchase account creation**: Will guests be offered an account after checkout? If so, when and how?
8. **Fraud controls**: What fraud checks apply to guest orders, and who approves them?
9. **Privacy**: What is the retention policy for guest personal data?
10. **Accessibility and performance targets**: What standards apply?
11. **Ownership**: Who is the PRD author, the accountable product owner, and the engineering and design leads?
12. **Timeline**: What are the milestones and target launch date?
13. **Rollout**: Will this launch to all mobile users at once, or be phased/tested first?
