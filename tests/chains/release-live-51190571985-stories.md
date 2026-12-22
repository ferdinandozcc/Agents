# Backlog: Saved Carts

**Scope questions for the PRD owner (not blocking):**
1. Does opening a saved cart replace the current cart or merge into it? US-2 assumes the shopper is asked to choose.
2. Should a saved cart that is about to expire show a warning? The PRD doesn't require one, so it is not included.

---

## Theme A: Saving and returning to carts

### US-1: Save the current cart with a name
**As a** signed-in shopper, **I want** to save my current cart and give it a name **so that** I can come back to it later on another device.

**Acceptance criteria**
- Given I am signed in and my cart has at least one item, when I choose "Save cart" and enter a name, then a saved cart with that name and the current items and quantities is created.
- Given I submit the save form without a name, when I confirm, then I see a validation message and nothing is saved.
- Given I enter a name that already belongs to one of my saved carts, when I confirm, then I am asked to choose a different name or replace the existing cart.
- Given my cart is empty, when I view the cart page, then "Save cart" is disabled or hidden.
- Given the save succeeds, when it completes, then I see a confirmation and my active cart is left unchanged.

**Estimate:** 5 points
**Dependencies:** Shopper authentication (existing)
**Labels:** frontend, backend, API
**Serves:** FR-1

### US-2: View my saved carts and open one
**As a** signed-in shopper, **I want** to see my saved carts and open one **so that** I can continue shopping from where I left off.

**Acceptance criteria**
- Given I have saved carts, when I open "Saved carts", then I see each cart's name, item count and saved date.
- Given I have no saved carts, when I open "Saved carts", then I see an empty state explaining how to save one.
- Given I select a saved cart, when I choose "Open", then its items and quantities are loaded into my active cart.
- Given my active cart already has items, when I open a saved cart, then I am asked whether to replace or merge before anything changes.

**Estimate:** 5 points
**Dependencies:** US-1
**Labels:** frontend, backend, API, UX
**Serves:** FR-1

### US-3: Saved carts list loads quickly
**As a** signed-in shopper with many saved carts, **I want** the saved carts list to open quickly **so that** I am not kept waiting.

**Acceptance criteria**
- Given I have 20 saved carts, when I open the list, then it is fully displayed in under 2 seconds.
- Given a test account with 20 saved carts, when a performance test runs in CI or staging, then it fails if the 2-second limit is exceeded.
- Given I have more saved carts than I can see at once, when the list loads, then the response time doesn't noticeably degrade compared with 20 carts.

**Estimate:** 3 points
**Dependencies:** US-2
**Labels:** backend, API, performance
**Serves:** NFR-1

---

## Theme B: Cart lifecycle and price trust

### US-4: Remove saved carts after 30 days
**As a** shopper, **I want** saved carts to be removed automatically after 30 days **so that** my saved list does not fill with stale carts.

**Acceptance criteria**
- Given a saved cart was created 30 days ago, when the expiry job runs, then the cart is removed.
- Given a saved cart is younger than 30 days, when the expiry job runs, then it is kept.
- Given a saved cart has been removed, when I view my saved carts, then it no longer appears.
- Given the expiry job fails part-way through, when it is re-run, then it completes without errors or duplicate effects.

**Estimate:** 2 points
**Dependencies:** US-1
**Labels:** backend, data
**Serves:** FR-2

*Note: the PRD says "kept for 30 days" without saying whether the clock starts at creation or at the last change. This story assumes creation. Please confirm.*

### US-5: Notice when a saved item's price has changed
**As a** signed-in shopper, **I want** to see a notice when the price of an item in a saved cart has changed since I saved it **so that** I am not surprised by a price at checkout.

**Acceptance criteria**
- Given an item's current price differs from its price when saved, when I view the saved cart, then that item shows a notice with the old and new price.
- Given no item prices have changed, when I view the saved cart, then no price notice is shown.
- Given prices have changed, when I view the saved carts list, then the affected carts are marked.
- Given I open a saved cart with changed prices, when it loads into my cart, then the current price is used and the notice stays visible.
- Given an item is no longer available, when I view the saved cart, then I see that it is unavailable instead of a price notice.

**Estimate:** 5 points
**Dependencies:** US-1, US-2, product pricing service
**Labels:** frontend, backend, API, UX
**Serves:** FR-3

---

## Theme C: Support tooling

### US-6: Support staff view a shopper's saved carts (read-only)
**As a** support agent, **I want** to view a shopper's saved carts in read-only mode **so that** I can help with cart questions without changing anything.

**Acceptance criteria**
- Given I have the support role, when I look up a shopper, then I can see their saved carts with names, items, quantities and saved dates.
- Given I am viewing a shopper's saved cart, when I look for edit, delete or open actions, then none are available.
- Given I do not have the support role, when I try to reach this view or its API, then access is denied.
- Given a write request is sent for a shopper's saved cart using a support account, when it is processed, then it is rejected.

**Estimate:** 5 points
**Dependencies:** US-1, support tool role and permissions
**Labels:** frontend, backend, API, security
**Serves:** FR-4

---

**Out of scope (per PRD):** sharing a saved cart with another person, and saved carts for shoppers who are not signed in.

DATA
US-1: FR-1
US-2: FR-1
US-3: NFR-1
US-4: FR-2
US-5: FR-3
US-6: FR-4