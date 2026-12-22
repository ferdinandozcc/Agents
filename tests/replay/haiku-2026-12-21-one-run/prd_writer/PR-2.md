I saved the PRD to `PRD-guest-checkout-mobile.md`. I drafted it from the details you gave without a full interview, so the gaps are marked TBD and listed in Open Questions.

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers, who have no existing account, are the most affected group. Each account prompt is a point where a shopper who wants to buy can leave instead.

## 2. Goals & Success Metrics

### Goals

- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider.

### Success Metrics

| Metric | Baseline | Target |
|---|---|---|
| Checkout conversion (mobile) | 2.1% | 2.6% |

Measurement window, segmentation, and guardrail metrics: TBD (see Open Questions).

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has not bought from us before and has no account.
- Wants to finish the purchase quickly and does not want to commit to an account to do so.
- Is the primary target of this feature.

**Returning mobile shopper (secondary, must not regress)**
- Has an existing account and may sign in at checkout as today.
- The feature must not make their checkout worse.

## 4. User Stories

1. As a first-time mobile shopper, I want to pay without creating an account, so that I can finish buying on my phone.
2. As a first-time mobile shopper, I want checkout to request only the information needed to deliver my order and take payment, so that the form is quick to complete.
3. As a first-time mobile shopper, I want to see clearly that I can check out as a guest, so that I am not pushed toward account creation.
4. As a returning mobile shopper, I want to keep signing in at checkout, so that my saved details are used.
5. As the business, I want guest payments processed by our current provider, so that payment handling does not change.

## 5. Functional Requirements

**FR-1: Guest checkout option on mobile**
- On mobile checkout, a shopper who is not signed in can proceed as a guest.
- The account creation step is not required to place an order.

**FR-2: Guest information collection**
- Guest checkout collects the contact and delivery details needed to fulfil the order and send order updates. The exact field list: TBD.

**FR-3: Payment via current provider**
- Guest payments are taken through our current payment provider.
- No change to the provider, provider contract, or card-handling model.

**FR-4: Guest order confirmation**
- A guest receives an order confirmation with order details and a way to look up the order. The lookup method (for example, order number plus email): TBD.

**FR-5: Entry point and wording**
- The guest option is shown prominently on the mobile checkout entry screen. Final placement and copy: TBD with Design.

**FR-6: Returning shopper flow**
- Sign-in at checkout remains available and works as it does today.

**FR-7: Analytics**
- Track checkout starts, guest checkout selections, completed guest orders, and checkout conversion, split by guest and signed-in, on mobile.

## 6. Non-Functional Requirements

- **Performance**: Guest checkout must not add noticeable load time versus current checkout. Target threshold: TBD.
- **Security and privacy**: Guest personal data is handled under existing policies. Retention rules for guest data: TBD with Legal.
- **Compliance**: Payment card data stays within the current provider's scope. No new PCI scope is introduced by this feature (to be confirmed by Security).
- **Accessibility**: Guest checkout meets the same accessibility standard as the existing mobile checkout. Standard: TBD.
- **Reliability**: Guest checkout failures must show a clear error and keep entered data where possible. Thresholds: TBD.
- **Platforms**: Mobile only for this release. Desktop behaviour is unchanged.

## 7. Out of Scope

- **Gift cards** (explicitly excluded from this release).
- Changes to the payment provider or addition of new payment methods.
- Changes to desktop checkout.
- Changes to the account creation or sign-in experience outside checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider must support guest transactions under our existing setup. Confirmation: TBD.
- Order management and email systems must accept orders without an account. Confirmation: TBD.
- Analytics instrumentation for checkout funnel.

**Risks**
- Guest orders may make it harder to link repeat purchases to a customer. Mitigation: TBD.
- Fraud exposure may increase for guest orders. Mitigation and review: TBD with Risk.
- Returning shoppers may be confused by the new option. Mitigation: clear copy and sign-in path (FR-5, FR-6).
- Conversion may not reach target even if guest checkout works. Mitigation: monitor funnel by step.

## 9. Timeline

TBD. No dates or estimates have been set.

## 10. Open Questions

1. Who is the PRD owner and what is the sign-off group?
2. What is the measurement window for the 2.1% to 2.6% checkout conversion target, and how is conversion defined (sessions or users, which events)?
3. Are there guardrail metrics (for example, fraud rate, support contacts, refund rate)? What are their thresholds?
4. Exact guest field list (FR-2), and is any field required by the current provider?
5. Will guests be offered account creation after purchase? If so, is it in this release?
6. How will guests look up orders (FR-4)?
7. Does the current payment provider support guest transactions under our existing setup (dependency)?
8. Fraud review rules for guest orders: who owns them and what changes?
9. Data retention rules for guest personal data.
10. Accessibility standard and performance threshold.
11. Release timeline and rollout plan (for example, staged rollout or A/B test).
12. Is the 2.1% baseline measured on mobile only, and over what period?

# Product Requirements Document: Mobile Guest Checkout

**Author**: TBD
**Date**: 2026-12-21
**Status**: Draft
**Version**: 1.0

---

## 1. Problem Statement

Mobile shoppers abandon checkout because guest checkout asks them to create an account. First-time mobile shoppers, who have no existing account, are the most affected group. Each account prompt is a point where a shopper who wants to buy can leave instead.

## 2. Goals & Success Metrics

### Goals

- Let mobile shoppers complete a purchase as a guest, without creating an account.
- Keep payment processing with our current payment provider.

### Success Metrics

| Metric | Baseline | Target |
|---|---|---|
| Checkout conversion (mobile) | 2.1% | 2.6% |

Measurement window, segmentation, and guardrail metrics: TBD (see Open Questions).

## 3. User Personas

**First-time mobile shopper**
- Shops on a mobile device.
- Has not bought from us before and has no account.
- Wants to finish the purchase quickly and does not want to commit to an account to do so.
- Is the primary target of this feature.

**Returning mobile shopper (secondary, must not regress)**
- Has an existing account and may sign in at checkout as today.
- The feature must not make their checkout worse.

## 4. User Stories

1. As a first-time mobile shopper, I want to pay without creating an account, so that I can finish buying on my phone.
2. As a first-time mobile shopper, I want checkout to request only the information needed to deliver my order and take payment, so that the form is quick to complete.
3. As a first-time mobile shopper, I want to see clearly that I can check out as a guest, so that I am not pushed toward account creation.
4. As a returning mobile shopper, I want to keep signing in at checkout, so that my saved details are used.
5. As the business, I want guest payments processed by our current provider, so that payment handling does not change.

## 5. Functional Requirements

**FR-1: Guest checkout option on mobile**
- On mobile checkout, a shopper who is not signed in can proceed as a guest.
- The account creation step is not required to place an order.

**FR-2: Guest information collection**
- Guest checkout collects the contact and delivery details needed to fulfil the order and send order updates. The exact field list: TBD.

**FR-3: Payment via current provider**
- Guest payments are taken through our current payment provider.
- No change to the provider, provider contract, or card-handling model.

**FR-4: Guest order confirmation**
- A guest receives an order confirmation with order details and a way to look up the order. The lookup method (for example, order number plus email): TBD.

**FR-5: Entry point and wording**
- The guest option is shown prominently on the mobile checkout entry screen. Final placement and copy: TBD with Design.

**FR-6: Returning shopper flow**
- Sign-in at checkout remains available and works as it does today.

**FR-7: Analytics**
- Track checkout starts, guest checkout selections, completed guest orders, and checkout conversion, split by guest and signed-in, on mobile.

## 6. Non-Functional Requirements

- **Performance**: Guest checkout must not add noticeable load time versus current checkout. Target threshold: TBD.
- **Security and privacy**: Guest personal data is handled under existing policies. Retention rules for guest data: TBD with Legal.
- **Compliance**: Payment card data stays within the current provider's scope. No new PCI scope is introduced by this feature (to be confirmed by Security).
- **Accessibility**: Guest checkout meets the same accessibility standard as the existing mobile checkout. Standard: TBD.
- **Reliability**: Guest checkout failures must show a clear error and keep entered data where possible. Thresholds: TBD.
- **Platforms**: Mobile only for this release. Desktop behaviour is unchanged.

## 7. Out of Scope

- **Gift cards** (explicitly excluded from this release).
- Changes to the payment provider or addition of new payment methods.
- Changes to desktop checkout.
- Changes to the account creation or sign-in experience outside checkout.

## 8. Dependencies & Risks

**Dependencies**
- Current payment provider must support guest transactions under our existing setup. Confirmation: TBD.
- Order management and email systems must accept orders without an account. Confirmation: TBD.
- Analytics instrumentation for checkout funnel.

**Risks**
- Guest orders may make it harder to link repeat purchases to a customer. Mitigation: TBD.
- Fraud exposure may increase for guest orders. Mitigation and review: TBD with Risk.
- Returning shoppers may be confused by the new option. Mitigation: clear copy and sign-in path (FR-5, FR-6).
- Conversion may not reach target even if guest checkout works. Mitigation: monitor funnel by step.

## 9. Timeline

TBD. No dates or estimates have been set.

## 10. Open Questions

1. Who is the PRD owner and what is the sign-off group?
2. What is the measurement window for the 2.1% to 2.6% checkout conversion target, and how is conversion defined (sessions or users, which events)?
3. Are there guardrail metrics (for example, fraud rate, support contacts, refund rate)? What are their thresholds?
4. Exact guest field list (FR-2), and is any field required by the current provider?
5. Will guests be offered account creation after purchase? If so, is it in this release?
6. How will guests look up orders (FR-4)?
7. Does the current payment provider support guest transactions under our existing setup (dependency)?
8. Fraud review rules for guest orders: who owns them and what changes?
9. Data retention rules for guest personal data.
10. Accessibility standard and performance threshold.
11. Release timeline and rollout plan (for example, staged rollout or A/B test).
12. Is the 2.1% baseline measured on mobile only, and over what period?
